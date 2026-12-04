# Installation

## Offline analysis

From the package root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-analysis.txt
```

This environment is sufficient for the offline reproduction and evaluator-test commands in `REPRODUCING.md`.

## Agent runtime

The reference agent source is under `code/agent/`. Create a separate environment for it:

```bash
cd code/agent
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Install `requirements-literature.txt` when PaperQA support is required. ORCA, OpenClaw, Neo4j, SSH/Slurm access, Avogadro 2, and model providers are external services and must be installed or configured separately.

Configure the templates under `code/agent/configs/`, then install the OpenClaw integration from `code/agent/`:

```bash
python scripts/install_openclaw_config_schema_driven.py \
  --project-root "$PWD" \
  --config ~/.openclaw/openclaw.json \
  --python "$PWD/.venv/bin/python" \
  --enable-workflow-hook

openclaw config validate
openclaw gateway restart
openclaw gateway status
```

The installer discovers all `SKILL.md` files recursively and installs the twelve bundled skills.

## Literature APIs

Configure `code/agent/configs/literature_qa.paperqa.json`:

| Service | Configuration | Requirement |
| --- | --- | --- |
| Literature LLM | `llm.model`, `llm.api_base`, `llm.api_key_env` | Required for candidate review and question answering; the default key variable is `THIRD_PARTY_API2`. The endpoint must support JSON object output. |
| OpenAlex | `OPENALEX_API_KEY`, configurable through `ingest.openalex_api_key_env` | A free key is recommended for regular searches; see [authentication](https://help.openalex.org/api/authentication/) and [account settings](https://openalex.org/settings/api). |
| Unpaywall | `PAPER_EMAIL`, or `UNPAYWALL_EMAIL` | Uses a contact email rather than a key; see [API documentation](https://data.unpaywall.org/products/api). Use your own address. |
| Crossref, arXiv, Europe PMC | No additional key in this integration | Public metadata and literature search. |
| Embeddings and PDF parsing | Local model and Python libraries | No additional API key. |

Replace the placeholder `llm.api_base` and select a model supported by that endpoint. For an OpenAI-compatible endpoint, use `openai/<model-name>`. `llm.api_key_env` names an environment variable; it must not contain the key itself. Candidate review and question answering share this configuration. Semantic Scholar and SerpAPI keys are not used by this workflow.

Set the following in the environment of the actual Harness/MCP service:

```bash
export THIRD_PARTY_API2='<model API key>'
export OPENALEX_API_KEY='<OpenAlex API key>'
export PAPER_EMAIL='<your contact email>'
```

The code does not automatically load `.env` files. The OpenClaw installer forwards the two default key variables explicitly; supply the email and any renamed variables through the target service environment or MCP `env` configuration as well. Restart the target service after changing its environment. Offline evaluation does not require these APIs.

After installing `requirements-literature.txt`, download the default embedding model under the same system user and Python environment as the MCP service:

```bash
python -c 'from sentence_transformers import SentenceTransformer; SentenceTransformer("sentence-transformers/multi-qa-MiniLM-L6-cos-v1")'
```

Runtime embedding loads only local files. Prepare the model cache on each deployment host; PDF parsing also runs locally.

## Knowledge graph

`results/knowledge_graph/chemcompute.dump` can be restored into a compatible Neo4j instance. Check the syntax supported by the installed Neo4j version before loading:

```bash
neo4j-admin database load --help
```

To build a new graph instead, follow `code/knowledge_graph_builder/README.md`.
