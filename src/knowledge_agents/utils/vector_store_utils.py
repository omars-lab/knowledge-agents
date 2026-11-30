"""
Vector store utilities for note embeddings and text processing.
"""
from __future__ import annotations

import base64
import logging
import re
import struct
from typing import List

from openai import OpenAI

logger = logging.getLogger(__name__)


# Token limit for text-embedding-3-small (8191 tokens)
EMBEDDING_TOKEN_LIMIT = 8191

# Rough token estimation: ~1 token per 4 characters for English text
# This is a conservative estimate for OpenAI's tokenizer
CHARS_PER_TOKEN_ESTIMATE = 4


def normalize_text(text: str) -> str:
    """
    Normalize text before embedding: clean whitespace, normalize newlines.

    Args:
        text: Raw text to normalize

    Returns:
        Normalized text with cleaned whitespace
    """
    if not text:
        return ""
    # Normalize whitespace: collapse multiple spaces, strip
    text = re.sub(r"\s+", " ", text)
    # Normalize newlines to spaces
    text = re.sub(r"\n+", " ", text)
    # Strip leading/trailing whitespace
    return text.strip()


def estimate_tokens(text: str) -> int:
    """
    Estimate token count for a text string.

    Uses a conservative estimate: ~1 token per 4 characters.
    For more accurate counting, use tiktoken library with 'cl100k_base' encoding.

    Args:
        text: Text to estimate tokens for

    Returns:
        Estimated token count
    """
    if not text:
        return 0
    # Conservative estimate: ~1 token per 4 characters
    # Actual ratio varies by language and content
    return len(text) // CHARS_PER_TOKEN_ESTIMATE + 1


def validate_token_limit(text: str, max_tokens: int = EMBEDDING_TOKEN_LIMIT) -> None:
    """
    Validate that text doesn't exceed token limit for embedding.

    Args:
        text: Text to validate
        max_tokens: Maximum allowed tokens (default: 8191 for text-embedding-3-small)

    Raises:
        ValueError: If text exceeds token limit
    """
    estimated_tokens = estimate_tokens(text)
    if estimated_tokens > max_tokens:
        raise ValueError(
            f"Text exceeds token limit: {estimated_tokens} tokens (max: {max_tokens}). "
            f"Text length: {len(text)} characters. Consider chunking or shortening the text."
        )


def generate_embeddings(
    texts: List[str],
    openai_client: OpenAI,
    embedding_model: str,
    batch_size: int = 100,
) -> List[List[float]]:
    """
    Generate embeddings for texts in batches, through LM Studio's OpenAI-style API.

    Args:
        texts: List of text strings to embed
        openai_client: A synchronous OpenAI client pointed at LM Studio
        embedding_model: LM Studio's own model id, e.g. text-embedding-qwen3-embedding-8b
        batch_size: Number of texts to process per batch (default: 100)

    Returns:
        List of embedding vectors (each vector is a list of floats)

    Raises:
        ValueError: If the client or model is missing
        Exception: If embedding generation fails for any batch
    """
    if openai_client is None or not embedding_model:
        raise ValueError(
            "generate_embeddings needs an LM Studio client and an embedding model id; "
            "build one with OpenAI(base_url=DEFAULT_LM_STUDIO_URL, api_key=DEFAULT_LM_STUDIO_KEY) "
            "from knowledge_agents.services.summarizer."
        )
    model = embedding_model
    logger.debug(f"Using client with base_url: {getattr(openai_client, 'base_url', None)}")

    all_embeddings = []
    total_batches = (len(texts) - 1) // batch_size + 1

    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        batch_num = i // batch_size + 1
        logger.info(
            f"Generating embeddings for batch {batch_num}/{total_batches} "
            f"({len(batch)} texts) using model: {model}"
        )

        try:
            # LM Studio doesn't support encoding_format, so it is never passed.
            embedding_kwargs = {
                "input": batch,
                "model": model,
            }

            logger.debug(f"Calling embeddings.create with {len(batch)} texts")
            result = openai_client.embeddings.create(**embedding_kwargs)
            logger.debug(f"Got result type: {type(result)}")

            # Extract embeddings and ensure they're in the correct format (list of floats)
            batch_embeddings = []
            # Access result.data - should be a list for sync OpenAI client
            # Store it in a variable first to avoid any property access issues
            try:
                # Get the data attribute directly
                data_attr = getattr(result, 'data', None)
                if data_attr is None:
                    raise ValueError("result.data is None - embeddings.create() returned invalid response")
                
                logger.debug(f"result.data type: {type(data_attr)}")
                
                # Check if it's awaitable (shouldn't be for sync client)
                if hasattr(data_attr, '__await__'):
                    raise ValueError(
                        f"result.data is awaitable (async), but using sync client. "
                        f"Type: {type(data_attr)}. This suggests the client is async."
                    )
                
                # Convert to list explicitly to avoid any iteration issues
                if isinstance(data_attr, list):
                    data_list = data_attr
                else:
                    # Try to convert if it's iterable
                    try:
                        data_list = list(data_attr)
                    except (TypeError, ValueError) as e:
                        logger.error(f"Could not convert result.data to list: {e}, type: {type(data_attr)}")
                        raise ValueError(f"result.data is not a list or iterable: {type(data_attr)}")
                
            except AttributeError as e:
                logger.error(f"Error accessing result.data attribute: {e}")
                raise ValueError(f"result object missing 'data' attribute: {type(result)}")
            except Exception as e:
                logger.error(f"Unexpected error accessing result.data: {e}")
                raise
            
            # Now iterate over the list
            for data in data_list:
                embedding = data.embedding
                # Ensure embedding is a list of floats (not base64 string)
                if isinstance(embedding, str):
                    # If somehow we got a base64 string, decode it
                    try:
                        decoded_bytes = base64.b64decode(embedding)
                        embedding = list(
                            struct.unpack(f"{len(decoded_bytes)//4}f", decoded_bytes)
                        )
                        logger.warning(
                            "Received base64 embedding, decoded to float array"
                        )
                    except Exception as e:
                        logger.error(f"Failed to decode base64 embedding: {e}")
                        raise
                elif not isinstance(embedding, list):
                    logger.error(f"Unexpected embedding format: {type(embedding)}")
                    raise ValueError(f"Expected list of floats, got {type(embedding)}")
                batch_embeddings.append(embedding)

            all_embeddings.extend(batch_embeddings)
        except Exception as e:
            logger.error(f"Error generating embeddings for batch {batch_num}: {e}")
            raise

    return all_embeddings
