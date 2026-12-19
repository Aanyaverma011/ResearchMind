# 🔬 ResearchMind — Multi-Agent AI Research Assistant

> An AI-powered research assistant that automates web research through a structured workflow:
> Search → Read → Write → Critique.

ResearchMind uses LangChain, Groq, and Tavily to gather web information, extract relevant content from webpages, generate structured research reports, and evaluate the generated output.

[![Live Demo](https://img.shields.io/badge/Live-Demo-success?style=for-the-badge)](https://research-mind-ai-agent.streamlit.app/)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github)](https://github.com/Aanyaverma011/ResearchMind)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Multi--Agent-orange?style=for-the-badge)](https://www.langchain.com/)


---

## 🌐 Live Demo

🚀 **Try ResearchMind here:**

👉 **[Open ResearchMind](https://research-mind-ai-agent.streamlit.app/)**

The application is deployed using **Streamlit Community Cloud** and can be accessed directly from a web browser.

---

## 📌 Overview

**ResearchMind** is designed to simplify the process of researching a topic and generating a concise, structured report.

Instead of relying on a single LLM call, it uses a multi-stage workflow consisting of **two specialized LangChain agents and two LLM chains**:

1. 🔎 **Search Agent** — Uses the Tavily search tool to discover relevant web sources.
2. 📖 **Reader Agent** — Selects one relevant URL and extracts useful information from the webpage.
3. ✍️ **Writer** — Uses the collected research to generate a structured report.
4. 🧐 **Critic** — Evaluates the generated report and provides feedback and an overall score.

This creates a complete **Search → Read → Write → Critique** research workflow.

The Search and Reader components are tool-enabled agents, while Writer and Critic are prompt-based LLM chains.

---

# 🧠 Architecture

```text
                    ┌──────────────────┐
                    │      User        │
                    │  Research Topic  │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   Search Agent   │
                    │                  │
                    │   Tavily Search  │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   Reader Agent   │
                    │                  │
                    │ Scrape Relevant  │
                    │     Source       │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │      Writer      │
                    │                  │
                    │ Generate Report  │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │      Critic      │
                    │                  │
                    │ Evaluate Report  │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │  Final Research  │
                    │      Report      │
                    └──────────────────┘
```

---

## ✨ Key Features

### 🔎 AI-Powered Web Research

- Searches the web using the Tavily API.
- Retrieves relevant search results, titles, URLs, and snippets.
- Retrieves up to three search results per query.

### 🤖 Multi-Stage AI Workflow

- Two specialized agents handle web search and source reading.
- Two LLM chains handle report writing and evaluation.
- Each component has a clearly defined responsibility.

### 📖 Webpage Content Extraction

- Uses Requests to retrieve webpage content.
- Uses BeautifulSoup to parse HTML and extract readable text.
- Removes common irrelevant HTML elements before extracting content.

### 📝 Automated Report Generation

The Writer generates a structured report containing:

- Introduction
- Key Findings
- Conclusion
- Sources

### 🧐 AI-Based Report Evaluation

The Critic evaluates the generated report based on:

- Factual quality
- Clarity
- Completeness
- Structure

It provides a score out of 10, along with strengths, improvement suggestions, and a verdict.

The critique is an LLM-generated assessment, not independent verification of every factual claim.

### 📚 Research History

- Stores previous research topics and generated reports.
- Uses a local JSON file (`research_history.json`) for history storage.

### 🎨 Interactive Multi-Page Streamlit Website

- Modern, responsive design with a custom navbar, landing sections, and footer
- Research topic input with quick topics and one-click topic cards
- Pipeline execution status
- Research history in the sidebar
- Report display
- Source information and links
- Critic feedback and score
- Report export in Markdown and text formats

---

## 🗂️ Pages

| Page | Purpose |
|------|---------|
| **Home** | Hero section, research tool, results, popular topics, and FAQ preview |
| **About Us** | Mission, who ResearchMind is for, and the creator |
| **How It Works** | Step-by-step explanation of the Search → Read → Write → Critique workflow |
| **FAQ** | Answers to common questions, grouped by category |
| **Contact** | Email details and a message form that opens the user's email app |
| **About** | The idea behind the project and the technology stack |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| LangChain | AI agent and LLM orchestration |
| Groq | Fast LLM inference |
| Tavily | Web search |
| BeautifulSoup | Web scraping and HTML parsing |
| Requests | Handling HTTP requests |
| Streamlit | Interactive web application development |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and source management |
| Streamlit Community Cloud | Application deployment |

---

## 🔄 How It Works

**Step 1 — Enter a Research Topic**

The user enters a research topic in the ResearchMind interface.

Example:

```text
Artificial Intelligence in Healthcare
```

**Step 2 — Search Agent**

The Search Agent uses the Tavily search tool to discover relevant web sources.

It collects:

1. Source titles
2. URLs
3. Relevant snippets
4. Recent information

**Step 3 — Reader Agent**

The Reader Agent selects one relevant URL from the search results and invokes the webpage scraping tool.

The scraping process:

1. Sends an HTTP request using Requests.
2. Parses the returned HTML using BeautifulSoup.
3. Removes common unnecessary elements such as scripts, styles, navigation, and footer sections.
4. Extracts readable text and limits the extracted content to 5,000 characters.

**Step 4 — Writer Chain**

The Writer Chain receives the research topic and collected research information.

It generates a structured report containing an introduction, key findings, conclusion, and sources.

**Step 5 — Critic Chain**

The Critic evaluates the generated report and provides:

```text
Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

Verdict:
...
```

**Step 6 — Final Result**

The Streamlit application presents the generated report, source information, and critic feedback.

Users can also access previous research entries and export reports.
<img width="1470" height="956" alt="Screenshot 2026-12-19 at 3 52 17 PM" src="https://github.com/user-attachments/assets/ca2559dd-1217-42c8-a2ab-e9f2b10680ee" />
<img width="1470" height="956" alt="Screenshot 2026-12-19 at 3 52 42 PM" src="https://github.com/user-attachments/assets/3f062dc3-3534-464b-ae59-7a56f7fb2b70" />

<img width="1470" height="956" alt="Screenshot 2026-12-19 at 3 52 26 PM" src="https://github.com/user-attachments/assets/cfff842a-408d-4606-b34f-2d7ae173cb31" />

<img width="1470" height="956" alt="Screenshot 2026-12-19 at 3 52 31 PM" src="https://github.com/user-attachments/assets/26dbaddb-c4e0-4a9f-87dc-9e1f9f3c327d" />

<img width="1470" height="956" alt="Screenshot 2026-12-19 at 3 52 36 PM" src="https://github.com/user-attachments/assets/8d842843-382e-441d-8a77-dcfe7fc31840" />


---

## 📂 Project Structure

```text
ResearchMind/
│
├── app.py                  # Home page: hero, research tool, results, landing sections
│
├── ui.py                   # Shared design: theme CSS, navbar, sections, footer
│
├── agents.py               # Search & Reader agents + Writer & Critic chains
│
├── tools.py                # Tavily search and web scraping tools
│
├── pipeline.py             # Command-line version of the research pipeline
│
├── pages/                  # Additional website pages
│   ├── 1_About_Us.py
│   ├── 2_How_It_Works.py
│   ├── 3_FAQ.py
│   ├── 4_Contact.py
│   └── 5_About.py
│
├── assets/                 # Logo files
│
├── static/                 # Poppins font files
│
├── .streamlit/
│   └── config.toml         # Streamlit theme and server settings
│
├── requirements.txt        # Python dependencies
│
├── .gitignore              # Ignored files and secrets
│
└── README.md               # Project documentation
```

---

## ⚙️ Installation & Setup

**1. Clone the Repository**

```bash
git clone https://github.com/Aanyaverma011/ResearchMind.git
cd ResearchMind
```

**2. Create a Virtual Environment**

```bash
python -m venv .venv
```

Activate it:

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

**3. Install Dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API Keys**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

⚠️ Never commit your `.env` file or API keys to GitHub.

**5. Run the Application**

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔐 Environment Variables

ResearchMind requires the following API keys:

| Variable | Purpose |
|----------|---------|
| `GROQ_API_KEY` | Provides LLM inference through Groq |
| `TAVILY_API_KEY` | Provides web search capabilities |

For deployment, these keys are configured securely using Streamlit Secrets rather than being stored in the GitHub repository.

---

## ☁️ Deployment

ResearchMind is deployed on Streamlit Community Cloud.

The deployment workflow is:

```text
GitHub Repository
        │
        ▼
Streamlit Community Cloud
        │
        ▼
Install requirements.txt
        │
        ▼
Configure Streamlit Secrets
        │
        ▼
Deploy Application
        │
        ▼
Public ResearchMind URL
```

The live application is available here:

👉 [ResearchMind — Live Demo](https://research-mind-ai-agent.streamlit.app/)

---

## 🚀 Future Improvements

Some possible improvements for future versions include:

- Multiple-source research instead of a single source
- PDF and document research
- Citation generation
- Export reports as PDF
- More advanced source verification
- Research topic suggestions
- User authentication
- Database-backed research history
- More specialized research agents
- Improved report visualization

---

## 🎯 Learning Outcomes

Building ResearchMind helped explore practical concepts including:

- Multi-agent AI systems
- LangChain agent orchestration
- LLM-powered applications
- Prompt engineering
- Web search API integration
- Web scraping and HTML parsing
- AI-generated content evaluation
- Streamlit application development and multi-page UI design
- API integration and environment variable management
- Git & GitHub and cloud deployment

---

## 👩‍💻 Author

**Aanya Verma**

B.Tech Computer Science & Engineering
IET Lucknow

**Connect**

- 💻 GitHub: https://github.com/Aanyaverma011
- 💼 LinkedIn: https://www.linkedin.com/in/aanya-verma-74a1872a3/

If you find ResearchMind useful or interesting, consider giving the repository a ⭐ on GitHub!
