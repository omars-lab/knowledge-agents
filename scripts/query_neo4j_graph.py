#!/usr/bin/env python3
"""
Query Neo4j Knowledge Graph for Note Questions

PURPOSE: Answer questions about notes using Neo4j graph and vector search
SCOPE: Combines vector search with graph patterns to provide contextual answers

This script:
- Performs vector search to find relevant notes
- Uses graph patterns to find related entities and relationships
- Uses LLM to synthesize answers from graph context

Embeddings and the answer both come from LM Studio, called directly (the LiteLLM proxy is
retired; see docs/issues/retire-openai-agent-path.md). LM_STUDIO_URL overrides the address and
QUERY_MODEL the answering model.
"""

import argparse
import asyncio
import logging
import os
import sys

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from knowledge_agents.config.api_config import Settings
from knowledge_agents.config.logging_config import setup_logging
from knowledge_agents.clients.neo4j_client import Neo4jClientManager
from knowledge_agents.services.summarizer import (
    DEFAULT_LM_STUDIO_KEY,
    DEFAULT_LM_STUDIO_URL,
    DEFAULT_MODEL,
)

# Neo4j and LangChain imports
from langchain_community.graphs import Neo4jGraph
from langchain_community.vectorstores import Neo4jVector
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAIEmbeddings
from openai import AsyncOpenAI

# Configure logging
setup_logging()
logger = logging.getLogger(__name__)

LM_STUDIO_URL = os.getenv("LM_STUDIO_URL", DEFAULT_LM_STUDIO_URL)
# LM Studio's own model ids, without the proxy's "lm_studio/" prefix.
EMBED_MODEL = "text-embedding-qwen3-embedding-8b"
QUERY_MODEL = os.getenv("QUERY_MODEL", DEFAULT_MODEL)
# Qwen3.5 spends ~900 tokens reasoning even with thinking off (CLAUDE.md gotcha 11).
QUERY_MAX_TOKENS = 3000


async def query_neo4j_graph(
    question: str,
    settings: Settings,
    max_results: int = 5,
) -> str:
    """
    Query Neo4j graph to answer a question about notes.

    Args:
        question: User's question
        settings: Settings (Neo4j address and index)
        max_results: Maximum number of results to return

    Returns:
        Answer to the question
    """
    # Get Neo4j driver
    neo4j_manager = Neo4jClientManager(settings=settings)
    driver = neo4j_manager.get_driver()

    logger.info(
        "ev=lm_studio url=%s embed_model=%s query_model=%s",
        LM_STUDIO_URL, EMBED_MODEL, QUERY_MODEL,
    )
    embedding_model = OpenAIEmbeddings(
        openai_api_base=LM_STUDIO_URL,
        openai_api_key=DEFAULT_LM_STUDIO_KEY,
        model=EMBED_MODEL,
        # LM Studio takes plain text; langchain otherwise sends token ids.
        check_embedding_ctx_length=False,
    )
    
    # Create Neo4jVector for vector search
    try:
        vector_store = Neo4jVector.from_existing_index(
            embedding=embedding_model,
            url=settings.neo4j_uri,
            username=settings.neo4j_username,
            password=settings.neo4j_password,
            database=settings.neo4j_database,
            index_name=settings.neo4j_vector_index_name,
        )
    except Exception as e:
        logger.error(f"Error creating vector store: {e}")
        logger.info("Vector index may not exist. Run seed_neo4j_vector_store.py first.")
        raise
    
    # Perform vector search
    logger.info(f"Performing vector search for: {question}")
    vector_results = vector_store.similarity_search(question, k=max_results)
    
    # Extract relevant note paths from vector search
    note_paths = []
    for doc in vector_results:
        # Extract file_path from metadata if available
        if hasattr(doc, 'metadata') and 'file_path' in doc.metadata:
            note_paths.append(doc.metadata['file_path'])
        # Or try to extract from page_content
        elif 'File:' in doc.page_content:
            note_paths.append(doc.page_content.split('\n')[0].replace('File: ', ''))
    
    logger.info(f"Found {len(note_paths)} relevant notes: {note_paths}")
    
    # Use graph patterns to find related entities
    graph = Neo4jGraph(
        url=settings.neo4j_uri,
        username=settings.neo4j_username,
        password=settings.neo4j_password,
        database=settings.neo4j_database,
    )
    
    # Query for entities related to the found notes
    related_entities_query = """
    MATCH (n:Note)
    WHERE n.file_path IN $note_paths
    MATCH (n)-[:CONTAINS]->(e:Entity)
    OPTIONAL MATCH (e)-[r]-(related:Entity)
    RETURN DISTINCT e.name as entity, 
           labels(e)[0] as entity_type,
           type(r) as relationship,
           related.name as related_entity,
           labels(related)[0] as related_type
    LIMIT 50
    """
    
    with driver.session(database=settings.neo4j_database) as session:
        result = session.run(related_entities_query, note_paths=note_paths)
        graph_context = []
        for record in result:
            graph_context.append({
                "entity": record["entity"],
                "entity_type": record["entity_type"],
                "relationship": record["relationship"],
                "related_entity": record["related_entity"],
                "related_type": record["related_type"],
            })
    
    logger.info(f"Found {len(graph_context)} related entities in graph")
    
    # Build context for LLM
    vector_context = "\n\n".join([doc.page_content for doc in vector_results])
    
    graph_context_str = "\n".join([
        f"- {ctx['entity']} ({ctx['entity_type']}) "
        f"{ctx['relationship']} {ctx['related_entity']} ({ctx['related_type']})"
        if ctx['related_entity'] else f"- {ctx['entity']} ({ctx['entity_type']})"
        for ctx in graph_context[:20]  # Limit to top 20
    ])
    
    # Create prompt for LLM
    prompt_template = PromptTemplate.from_template("""
You are a helpful assistant that answers questions about the user's personal notes using both vector search results and knowledge graph context.

## Question
{question}

## Relevant Notes (from vector search)
{vector_context}

## Related Entities and Relationships (from knowledge graph)
{graph_context}

## Instructions
1. Use the relevant notes to understand the context
2. Use the knowledge graph to find connections and relationships
3. Synthesize information from both sources to provide a comprehensive answer
4. Reference specific notes and entities when relevant
5. If information is not available, clearly state that

## Answer
""")
    
    prompt = prompt_template.format(
        question=question,
        vector_context=vector_context[:3000],  # Limit context size
        graph_context=graph_context_str,
    )
    
    # Get LLM response
    client = AsyncOpenAI(base_url=LM_STUDIO_URL, api_key=DEFAULT_LM_STUDIO_KEY)

    response = await client.chat.completions.create(
        model=QUERY_MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions about personal notes using knowledge graphs."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.1,
        max_tokens=QUERY_MAX_TOKENS,
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )

    answer = response.choices[0].message.content
    if not answer:
        raise RuntimeError(
            f"ev=empty_answer model={QUERY_MODEL} finish={response.choices[0].finish_reason} "
            f'msg="The model returned no text. Raise QUERY_MAX_TOKENS or pick another QUERY_MODEL."'
        )

    return answer


async def interactive_query_loop(settings: Settings) -> None:
    """Interactive loop for querying the graph."""
    print("\n" + "="*60)
    print("Neo4j Graph Query Interface")
    print("="*60)
    print("Type your questions about your notes. Type 'exit' to quit.\n")
    
    while True:
        try:
            question = input("Question: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                print("Goodbye!")
                break
            
            if not question:
                continue
            
            print("\nThinking...")
            answer = await query_neo4j_graph(question, settings)
            print(f"\nAnswer: {answer}\n")
            print("-"*60 + "\n")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            logger.error(f"Error processing question: {e}", exc_info=True)
            print(f"\nError: {e}\n")


def main():
    """Entry point for the script."""
    parser = argparse.ArgumentParser(description="Query Neo4j knowledge graph for note questions")
    parser.add_argument(
        "--question",
        type=str,
        help="Question to ask (if not provided, starts interactive mode)",
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=5,
        help="Maximum number of vector search results (default: 5)",
    )
    
    args = parser.parse_args()
    
    try:
        settings = Settings()

        if args.question:
            # Single question mode
            answer = asyncio.run(
                query_neo4j_graph(args.question, settings, args.max_results)
            )
            print(f"\nQuestion: {args.question}")
            print(f"Answer: {answer}\n")
        else:
            # Interactive mode
            asyncio.run(interactive_query_loop(settings))
        
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

