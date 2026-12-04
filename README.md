# Autonomous-Research-Agent# 🔬 Autonomous Research Agent

An autonomous AI research agent built with **LangChain, LangGraph, and Groq**, following the **ReAct (Reasoning + Acting) framework** to conduct research, retrieve information from multiple sources, analyze findings, and generate structured research reports.

The agent intelligently selects research tools, gathers relevant information, and produces comprehensive reports that are automatically saved as Markdown files.

---

## 🚀 Overview

The Autonomous Research Agent is designed to simplify the research process by combining Large Language Models (LLMs) with specialized information retrieval tools.

Instead of relying only on its internal knowledge, the agent interacts with external sources to gather information, explore academic research, and synthesize findings into structured reports.

## ✨ Key Features

- **Autonomous Research:** Breaks down research questions and determines which tools to use.
- **ReAct Architecture:** Combines reasoning and tool execution through an iterative agent workflow.
- **Web Search:** Retrieves recent information and real-world developments using Tavily.
- **Academic Research:** Searches scientific papers and publications using arXiv.
- **Knowledge Retrieval:** Uses Wikipedia for foundational knowledge and background information.
- **Information Synthesis:** Combines retrieved information into coherent research reports.
- **Structured Reports:** Generates reports with clearly organized sections.
- **Automatic Report Saving:** Exports completed research reports as Markdown files.
- **Interactive CLI:** Allows users to submit multiple research queries through the terminal.

---

## 🏗️ Architecture

The system follows a modular architecture built around a LangGraph ReAct agent.

```text
                  User Research Query
                          |
                          v
                  Main Application
                       main.py
                          |
                          v
                 Research Controller
                   research.py
                          |
                          v
                  ReAct AI Agent
                    agent.py
                          |
                 +--------+--------+
                 |                 |
                 v                 v
             Groq LLM         Research Tools
               llm.py             |
                                  |
                    +-------------+-------------+
                    |             |             |
                    v             v             v
                 Tavily         arXiv       Wikipedia
                Web Search   Academic Search  Search
                    |             |             |
                    +-------------+-------------+
                                  |
                                  v
                        Information Analysis
                                  |
                                  v
                         Final Research Report
                                  |
                                  v
                         Markdown File (.md)
                                  |
                                  v
                              outputs/
```

### Research Workflow

1. **Understand:** Analyze the user's research question.
2. **Plan:** Identify the information needed and select suitable tools.
3. **Retrieve:** Search the web, academic papers, and background knowledge.
4. **Analyze:** Compare retrieved information and identify relevant findings.
5. **Synthesize:** Generate a structured research report.
6. **Export:** Save the final report as a Markdown file.

---

## 🛠️ Tech Stack

| Technology    | Purpose                                     |
| ------------- | ------------------------------------------- |
| Python        | Core programming language                   |
| LangChain     | LLM and tool integration                    |
| LangGraph     | Agent orchestration and workflow management |
| Groq          | LLM inference                               |
| GPT-OSS-120B  | Language model                              |
| Tavily        | Web search                                  |
| ArXiv         | Academic paper retrieval                    |
| Wikipedia     | General knowledge retrieval                 |
| python-dotenv | Environment variable management             |

---

## 📂 Project Structure

```text
Autonomous-Research-Agent/
│
├── src/
│   ├── __init__.py
│   ├── config.py       # Environment variables and configuration
│   ├── llm.py          # Groq LLM initialization
│   ├── tools.py        # Research tools configuration
│   ├── prompts.py      # Agent system prompt
│   ├── agent.py        # ReAct agent creation
│   └── research.py     # Research execution and report generation
│
├── outputs/
│   └── .gitkeep        # Keeps the output directory in Git
│
├── main.py             # Application entry point
├── .env                # API keys (not tracked by Git)
├── .env.example        # Environment variables template
├── .gitignore
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MohamedAymanDev/Autonomous-Research-Agent.git
```

```bash
cd Autonomous-Research-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project's root directory.

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

You can use `.env.example` as a template.

**Note:** Never commit your `.env` file or expose your API keys publicly.

### 5. Run the Application

```bash
python main.py
```

---

## 💻 Usage

After launching the application, enter your research topic in the terminal.

Example:

```text
============================================================
       AUTONOMOUS RESEARCH AGENT
============================================================

Enter your research topic below.
Type 'exit' to quit.

Research Topic: What are the latest applications of RAG in healthcare?
```

The agent will autonomously:

- Select appropriate research tools.
- Execute searches.
- Retrieve relevant information.
- Analyze the collected findings.
- Generate a structured research report.

To exit the application:

```text
Research Topic: exit
Goodbye!
```

---

## 📄 Generated Reports

Every successfully completed research task is automatically saved as a Markdown file inside the `outputs/` directory.

Example:

```text
outputs/
│
├── latest_applications_of_RAG_in_healthcare_20261205_013000.md
└── applications_of_AI_in_education_20261205_014500.md
```

### Report Structure

Each generated report follows this structure:

1. **Executive Summary**
2. **Key Findings & Analysis**
3. **Academic Insights**
4. **Conclusion**
5. **References & Sources**

---

## 🔐 Environment Variables

| Variable         | Description                   |
| ---------------- | ----------------------------- |
| `GROQ_API_KEY`   | API key for Groq inference    |
| `TAVILY_API_KEY` | API key for Tavily web search |

---

## ⚙️ Configuration

The main configuration parameters are defined in `src/config.py`.

| Parameter          | Default Value       | Description                  |
| ------------------ | ------------------- | ---------------------------- |
| MODEL_NAME         | openai/gpt-oss-120b | LLM model                    |
| TEMPERATURE        | 0.2                 | Controls response randomness |
| MAX_TOKENS         | 4096                | Maximum generation tokens    |
| REASONING_EFFORT   | low                 | Model reasoning effort       |
| MAX_SEARCH_RESULTS | 5                   | Maximum web search results   |
| MAX_AGENT_STEPS    | 40                  | Agent execution limit        |

---

## ⚠️ Limitations

- Research quality depends on the availability and relevance of retrieved sources.
- External APIs require valid API keys and internet connectivity.
- Generated reports should be reviewed before being used for academic or professional decisions.
- The agent may not retrieve every relevant publication or source.

---

## 🔮 Future Improvements

- [ ] Add source credibility evaluation.
- [ ] Implement research result caching.
- [ ] Add a Streamlit-based user interface.
- [ ] Support PDF report generation.
- [ ] Introduce multi-agent research workflows.
- [ ] Add research evaluation and quality metrics.
- [ ] Improve source verification and citation handling.

---

## 👨‍💻 Author

**Mohamed Ayman Yahya Abdel Salam**

AI Student | Machine Learning & Generative AI Enthusiast

---

⭐ If you find this project interesting, consider giving it a star!
