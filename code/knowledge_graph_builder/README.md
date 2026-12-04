# ORCA manual knowledge graph

This directory contains the supplied graph-building code. `../data/knowledge_graph/chemcompute.dump` is the supplied formal Neo4j database export, renamed for the `chemcompute` database used by the agent. Restore the dump to use the recorded graph without making construction-time model calls. See `../docs/INSTALLATION.md`.

For a new graph build, install `requirements.txt`, set `ORCA_ROOT_DIRECTORY` to `../data/knowledge_graph/manual_sections.zip` or an extracted `orca_manual_markdown` directory, and configure the output/model settings exposed in `orca_kg/config.py`. Run `python demo.py` from this directory. New graph construction is a separate model workload and was not executed during release preparation.

The loader preserves the section hierarchy and rejects missing input. `reload_snapshot_to_neo4j.py --help` describes importing a JSON graph snapshot produced by a new build. It does not import the binary dump; use Neo4j's administration tools for the dump.
