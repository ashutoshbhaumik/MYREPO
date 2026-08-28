# Python libraries used across agent development frameworks

This note covers two layers:

1. **Shared building blocks** — libraries that show up inside almost every Python agent stack, regardless of which framework you pick.
2. **Agent frameworks** — the orchestration products teams actually choose.

PyPI package names are in backticks.

## Shared libraries (the common stack)

These are the packages frameworks depend on, wrap, or expect you to use alongside them.

| Package | Role across frameworks |
| --- | --- |
| `pydantic` | Tool schemas, structured outputs, config, and request/response models. Used by LangChain, OpenAI Agents SDK, CrewAI, AutoGen, Pydantic AI, and most MCP servers. |
| `openai` | Default client for OpenAI and OpenAI-compatible APIs (Azure, Groq, vLLM, many gateways). Nearly every framework has an OpenAI chat/completions or Responses adapter. |
| `anthropic` | Claude client. First-class in LangChain, LlamaIndex, Pydantic AI, CrewAI, and Google ADK-style stacks. |
| `httpx` | Async HTTP for model APIs, tools, and webhooks. Replaces or sits next to `requests` in modern SDKs. |
| `tiktoken` | Token counting and context-window budgeting, mainly for OpenAI-family models. |
| `litellm` | One client for 100+ model providers. Used as a router inside CrewAI, OpenAI Agents SDK extras, and many custom runtimes. |
| `instructor` | Pydantic-validated structured generation on top of OpenAI-style APIs. Often used instead of a full framework for “one typed call.” |
| `mcp` | Official Model Context Protocol Python SDK. Tool discovery/calling in OpenAI Agents SDK, Pydantic AI, LangChain, and custom hosts. |
| `json-schema` / `griffe` | Function-to-tool schema generation (inspect signatures, emit JSON Schema for the model). |
| `tenacity` | Retries with backoff around flaky LLM and HTTP calls. |
| `orjson` / `msgspec` | Fast JSON for high-volume tool and trace payloads. |
| `sqlalchemy` / `aiosqlite` / `asyncpg` | Checkpoints, session memory, and durable agent state. |
| `numpy` / `pandas` | Tool-side data work; embeddings and eval tables. |
| `python-dotenv` | Local API keys and config. Ubiquitous in samples. |
| `opentelemetry-sdk` | Tracing/metrics export. LangSmith, Logfire, and custom traces all map onto this model. |
| `uvicorn` + `fastapi` / `starlette` | Serving agents as HTTP APIs and streaming SSE. |
| `websockets` | Realtime / voice agents and streaming transports. |
| `jinja2` | Prompt templates (LangChain, LlamaIndex, many custom stacks). |
| `chromadb` / `faiss-cpu` / `qdrant-client` | Vector stores for RAG agents. |
| `sentence-transformers` | Local embeddings when you are not calling a hosted embedding API. |

### Typical layering

```
Your app
  └── Agent framework (LangGraph, CrewAI, Pydantic AI, …)
        ├── Model SDKs: openai, anthropic, google-genai, litellm
        ├── Schemas: pydantic, instructor, mcp
        ├── Runtime: httpx, tenacity, asyncio, uvicorn
        └── Memory / RAG: sqlalchemy, chromadb / llama-index / langchain-community
```

## Agent frameworks (Python)

| Library | Package | What it is best for |
| --- | --- | --- |
| **LangChain** | `langchain`, `langchain-core`, `langchain-openai`, … | Broadest integrations: models, tools, retrievers, document loaders. Fast prototyping. |
| **LangGraph** | `langgraph` | Stateful graphs, persistence, human-in-the-loop, production agent loops. Usually paired with LangChain tools. |
| **CrewAI** | `crewai` | Role-based multi-agent crews and higher-level Flows. Fast to stand up a team of specialists. |
| **LlamaIndex** | `llama-index` | Document ingestion, indexing, RAG, and event-driven Workflows. |
| **Pydantic AI** | `pydantic-ai` | Type-safe agents, typed tools/results, MCP, durable execution. Light compared with LangChain. |
| **OpenAI Agents SDK** | `openai-agents` | Small primitives (agents, tools, handoffs, sessions, tracing). OpenAI-first, provider-agnostic via LiteLLM/`any-llm`. |
| **Microsoft Agent Framework** | `agent-framework` (successor to AutoGen + Semantic Kernel) | Enterprise Microsoft / Azure stacks; graph workflows. AutoGen (`autogen`, `autogen-agentchat`) is largely maintenance-mode. |
| **Google ADK** | `google-adk` | Opinionated agent runtime for GCP / Gemini teams. |
| **Haystack** | `haystack-ai` | Pipeline-style RAG and agent components (deepset). |
| **Semantic Kernel** | `semantic-kernel` | Plugin-style agents; still used in Microsoft shops, overlapping with Agent Framework. |
| **Agno** (formerly Phidata) | `agno` | Fast, self-hosted multi-agent runtime. |
| **Smolagents** | `smolagents` | Hugging Face’s small code-acting agent library. |

## How teams usually combine them

- **LangChain + LangGraph** — LangChain for tools/models, LangGraph for the loop and checkpoints.
- **LlamaIndex + CrewAI / LangGraph** — LlamaIndex for retrieval, another framework for multi-agent orchestration.
- **Pydantic + Instructor + LiteLLM** — skip a heavy framework; typed calls and a model router.
- **OpenAI Agents SDK + MCP** — function tools plus external MCP servers.
- **Any framework + FastAPI + OpenTelemetry** — production HTTP surface and traces.

## Minimal install sets

**Typed single agent**

```bash
pip install pydantic-ai openai
```

**Graph / production loop**

```bash
pip install langgraph langchain-openai langchain-core
```

**Role-based multi-agent**

```bash
pip install crewai
```

**RAG-heavy agent**

```bash
pip install llama-index openai
```

**OpenAI-native + MCP**

```bash
pip install openai-agents mcp
```

## Choosing a starting point

| If you need… | Start with |
| --- | --- |
| Pause, resume, HITL, durable state | LangGraph |
| Role-based team of agents | CrewAI |
| Documents, indexing, RAG | LlamaIndex |
| Typed Python, small surface area | Pydantic AI |
| OpenAI Responses API + handoffs | OpenAI Agents SDK |
| One API for many model vendors | LiteLLM (with any of the above) |
| Tools as JSON Schema from functions | Pydantic (every framework does this) |
