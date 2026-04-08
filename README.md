# NebulaClaw

NebulaClaw is a local-first AI Agent CLI focused on observability, controllability, and extensibility.

## Highlights

- Observable agent flow with JSONL audit logs
- Sandboxed tool execution for safer operations
- Long-term + short-term memory management
- Heartbeat scheduler for recurring tasks
- Pluggable tools and dynamic skill loading

## Tech Stack

- Python 3.10+
- LangChain / LangGraph
- Typer / Prompt Toolkit / Rich
- SQLite / JSONL

## Quick Start

```bash
git clone <your-repo-url>
cd NebulaClaw
pip install -e .
```

Create `.env` from template:

```bash
cp .env.example .env
```

Example provider config:

```env
DEFAULT_PROVIDER=aliyun
DEFAULT_MODEL=qwen3.6-plus
OPENAI_API_KEY=your_api_key
OPENAI_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
```

Run CLI:

```bash
cyberclaw run
```

Monitor events:

```bash
cyberclaw monitor
```

## Structure

```text
cyberclaw/
  core/
    agent.py
    provider.py
    context.py
    logger.py
    heartbeat.py
    tools/
entry/
  cli.py
  main.py
workspace/
logs/
```

## Status

- DashScope/OpenAI-compatible providers supported
- Windows runtime compatibility fixes included
- Dual command entry: `nebulaclaw` and `cyberclaw`

## License

MIT
