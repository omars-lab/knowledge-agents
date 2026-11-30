#!/usr/bin/env python3
"""
Build Neo4j Knowledge Graph from NotePlan Files (Continuous Builder)

PURPOSE: Continuously process NotePlan files and update the knowledge graph in Neo4j
SCOPE: Monitors for new/updated notes and processes them using the graph builder agent

This script:
- Can be run as a continuous service to process new notes
- Uses seed_graph_database.py logic for actual graph building
- Designed to run in a container/service that processes notes as they're added/updated

Note: For initial seeding, use seed_graph_database.py instead.
"""

import asyncio
import logging
import os
import sys
import time
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from knowledge_agents.config.api_config import Settings
from knowledge_agents.config.logging_config import setup_logging

# Import the seeding function to reuse the logic
# Import from sibling script module
import importlib.util
_seed_graph_path = os.path.join(os.path.dirname(__file__), "seed_graph_database.py")
_seed_graph_spec = importlib.util.spec_from_file_location("seed_graph_database", _seed_graph_path)
_seed_graph_module = importlib.util.module_from_spec(_seed_graph_spec)
_seed_graph_spec.loader.exec_module(_seed_graph_module)
seed_graph_database_from_noteplan = _seed_graph_module.seed_graph_database_from_noteplan

# Configure logging
setup_logging()
logger = logging.getLogger(__name__)


async def build_neo4j_graph() -> None:
    """
    Main function to build Neo4j knowledge graph from NotePlan files.
    
    This is a wrapper around seed_graph_database_from_noteplan() for continuous building.
    """
    logger.info("Starting Neo4j graph building process (continuous mode)")
    
    # Reuse the seeding logic
    await seed_graph_database_from_noteplan()


def build_interval_seconds() -> int:
    """Seconds between passes, from GRAPH_BUILD_INTERVAL_SECONDS (default 3600). 0 means one pass, then exit.

    Before this, a pass exited 0 and Docker's restart policy started the next one about a minute
    later, so the notes were rescanned every minute and `make verify` saw the service as restarting.
    """
    raw = os.environ.get("GRAPH_BUILD_INTERVAL_SECONDS", "3600")
    try:
        value = int(raw)
    except ValueError:
        raise SystemExit(
            f"GRAPH_BUILD_INTERVAL_SECONDS is {raw!r}; set it to a whole number of seconds (0 = one pass)"
        )
    if value < 0:
        raise SystemExit(f"GRAPH_BUILD_INTERVAL_SECONDS is {value}; it must be 0 or more")
    return value


async def run_forever(interval: int) -> None:
    """One pass, then wait `interval` seconds, repeat. A failed pass is logged and retried next time."""
    while True:
        started = time.monotonic()
        try:
            await build_neo4j_graph()
            logger.info(f"ev=graph_pass_ok secs={time.monotonic() - started:.1f} next_in={interval}")
        except Exception as e:
            secs = time.monotonic() - started
            logger.error(f"ev=graph_pass_failed secs={secs:.1f} next_in={interval} err={e!r}", exc_info=True)
        await asyncio.sleep(interval)


def main():
    """Entry point for the script."""
    interval = build_interval_seconds()
    if interval:
        asyncio.run(run_forever(interval))
        return
    try:
        asyncio.run(build_neo4j_graph())
        logger.info("Neo4j graph building completed successfully")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

