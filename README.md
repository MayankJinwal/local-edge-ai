# Local Edge AI

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-qwen2.5%3A1.5b-000000)
![SQLite](https://img.shields.io/badge/Memory-SQLite-003B57?logo=sqlite&logoColor=white)
![Search](https://img.shields.io/badge/Search-DuckDuckGo-DE5833?logo=duckduckgo&logoColor=white)

A lightweight CLI-based AI assistant running locally via **Ollama (`qwen2.5:1.5b`)**, featuring persistent **SQLite** conversation memory, live web search grounding via **DuckDuckGo**, and dynamic UTC clock injection.

---

## Features

- **Local LLM Inference** — Communicates with the Ollama REST API using `qwen2.5:1.5b` (configurable model with a `120s` timeout for augmented prompts).
- **Persistent Memory** — Stores chat history in SQLite using `contextlib.closing` to safely close connections after every operation.
- **Live Web Grounding** — Uses `/search <query>` powered by `duckduckgo-search` (`ddgs`) to ground responses in web search snippets.
- **Context Control** — Includes `/clear` to wipe conversation history cleanly without manually deleting the database file.
- **Dynamic System Clock** — Injects the current UTC timestamp into the system prompt on every turn to reduce temporal hallucinations.

---

## Architecture

```text
local-edge-ai/
├── app/
│   └── main.py          # CLI loop & slash command routing (/search, /clear, exit/quit)
├── core/
│   └── engine.py        # Ollama REST API wrapper + dynamic UTC system prompt
├── memory/
│   └── store.py         # SQLite storage layer (MemoryStore) with safe connection handling
├── tools/
│   └── web_search.py    # DuckDuckGo snippet fetcher (WebSearchTool)
└── requirements.txt```


Quick Start

1. Clone the repository
git clone https://github.com/MayankJinwal/local-edge-ai.git
cd local-edge-ai

2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Pull the local model in Ollama
ollama pull qwen2.5:1.5b

5. Run the assistant
python -m app.main

Commands
Command 	      Description
/search<query>	  Fetches live DuckDuckGo snippets and answers strictly using those results
/clear	          Clears all stored conversation history from SQLite
exit / quit	      Exits the CLI session


Known Limitations
Cached Search Snippets: /search returns static web snippets rather than a live ticking clock, so it works best for factual lookups and recent information rather than real-time time checks.
Small Model Timezone Math: While the injected UTC timestamp is accurate, qwen2.5:1.5b can drift when mentally converting UTC to local offsets like EST or IST.


