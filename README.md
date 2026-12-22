# ResearcherAgent — Multi-Agent Research System

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL%20%26%20Agents-1C3C3C?logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq%20API-F55036)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)

An automated multi-agent research assistant built with **LangChain**, **Groq**, **Tavily**, and **Streamlit**. Enter any topic and four specialized steps collaborate — searching the web, scraping the best source, drafting a structured report, and reviewing it with critical feedback.

---

## Features

- **4-Stage Automated Pipeline** — Search → Read/Scrape → Write → Critique.
- **Multi-Strategy Web Scraper** — Falls back cleanly across `trafilatura`, `readability-lxml`, and `BeautifulSoup` for reliable article extraction.
- **Modern Streamlit UI (`ResearcherAgent`)** — Live step-by-step status cards (`WAITING` → `RUNNING` → `DONE` / `ERROR`), example topic chips, tabbed results view, and one-click Markdown (`.md`) report download.
- **Context-Budget Controls** — Bounded search snippets, scraped text, and output tokens to stay reliable under API rate limits (TPM).
- **CLI & UI Modes** — Run from the terminal (`main.py`) or via the web interface (`app.py`).

---

## Architecture

```mermaid
flowchart LR
    U["User Topic"] --> S["01 Search Agent<br/>(tavily_search)"]
    S --> R["02 Reader Agent<br/>(scrape_url)"]
    S --> W["03 Writer Chain<br/>(LCEL)"]
    R --> W
    W --> C["04 Critic Chain<br/>(LCEL)"]
    C --> O["Report + Feedback<br/>(CLI / Streamlit UI)"]
```

1. **Search Agent (`build_search_agent`)** — Uses the `tavily_search` tool to fetch the top 3 recent results with titles, URLs, and concise snippets.
2. **Reader Agent (`build_reader_agent`)** — Picks the most relevant URL from the search output and extracts readable text using `scrape_url`:
   - *Strategy 1:* `trafilatura` (best for blogs and articles)
   - *Strategy 2:* `readability-lxml` + `BeautifulSoup` ("Reader Mode" cleanup)
   - *Strategy 3:* `BeautifulSoup` full-page fallback after stripping boilerplate tags (`script`, `style`, `nav`, `header`, `footer`, `aside`, `form`)
3. **Writer Chain (`writer_chain`)** — An LCEL pipeline (`ChatPromptTemplate | llm | StrOutputParser()`) that combines search findings and scraped content into a structured report (Introduction, Key Findings, Conclusion, Sources).
4. **Critic Chain (`critic_chain`)** — An LCEL pipeline that scores the generated report (`x/10`) and provides strengths, areas to improve, and a one-line verdict.

Both `main.py` and `app.py` invoke `research_pipeline(topic, on_step=None)` in `src/pipelines/pipelines.py`. The optional `on_step` callback powers the live status updates in Streamlit while keeping the CLI usage simple.

---

## Project Structure

```text
Multi-Agent-Research-System/
├── app.py                      # Streamlit web UI (ResearcherAgent)
├── main.py                     # CLI entry point
├── requirements.txt            # Python dependencies
├── .env                        # API keys (not committed to Git)
├── .gitignore
├── README.md
└── src/
    ├── __init__.py
    ├── agents/
    │   ├── __init__.py
    │   └── agents.py           # Groq LLM, Search/Reader agents, Writer/Critic chains
    ├── pipelines/
    │   ├── __init__.py
    │   └── pipelines.py        # 4-step research_pipeline orchestration
    └── tools/
        ├── __init__.py
        └── tools.py            # tavily_search & scrape_url LangChain tools
```

---

## Technologies Used

| Category | Technology | Purpose |
| --- | --- | --- |
| **LLM & Orchestration** | `langchain`, `langchain-core`, `langchain-community`, `langchain-groq` | Agents, tool calling, and LCEL prompt/parser chains |
| **Inference Provider** | [Groq API](https://console.groq.com/) (`openai/gpt-oss-120b`) | Fast LLM inference for all 4 pipeline stages |
| **Web Search** | `tavily-python` | Real-time web search returning titles, URLs, and snippets |
| **Web Scraping & Parsing** | `requests`, `trafilatura`, `readability-lxml`, `beautifulsoup4`, `lxml` | Fetching HTML and extracting clean article text |
| **Frontend UI** | `streamlit` | Interactive dark-themed dashboard with live pipeline progress |
| **Utilities** | `python-dotenv`, `rich` | Environment variable loading and formatted console output |

---

## Installation

### Prerequisites

- **Python 3.11+** (recommended; Python 3.12+ works cleanly with modern LangChain packages)
- A **Groq API key** — get one from [console.groq.com](https://console.groq.com/)
- A **Tavily API key** — get one from [tavily.com](https://tavily.com/)

### 1. Clone the repository

```bash
git clone https://github.com/abdey53/Multi-Agent-Research-System.git
cd Multi-Agent-Research-System
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with your API keys (no quotes needed):

```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> **Note:** Make sure `.env` is listed in `.gitignore` so your API keys are never committed.

---

## Usage

### Run the Streamlit Web UI (Recommended)

```bash
streamlit run app.py
```

Open the local URL shown in your terminal (usually `http://localhost:8501`), enter a topic (or pick one of the **TRY →** examples), and click **Run Research Pipeline**. Once complete, switch between the **Final Report**, **Critic Feedback**, **Search Results**, and **Scraped Content** tabs, or download the report as Markdown.

### Run from the CLI

```bash
python main.py
```

To change the topic for CLI runs, edit the `topic` variable in `main.py`.

---

## Configuration Notes

- **Model selection:** Configured in `src/agents/agents.py` (`ChatGroq(model="openai/gpt-oss-120b", temperature=0, max_tokens=1024, max_retries=2)`). If your Groq account has different enabled models, list them with:
  ```bash
  python -c "import os; from dotenv import load_dotenv; from groq import Groq; load_dotenv(); print('\n'.join(m.id for m in Groq(api_key=os.getenv('GROQ_API_KEY')).models.list().data))"
  ```
- **Context & token limits:** To stay within Groq free-tier TPM limits, `MAX_SCRAPED_CHARS = 2000` is set in `src/tools/tools.py` and `MAX_CONTEXT_CHARS = 1800` is set in `src/pipelines/pipelines.py`. You can raise these if you are on a higher-tier API plan.

---

## Contributing

Contributions, issues, and feature suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is open source. Add a `LICENSE` file (such as MIT) to specify your preferred terms.
