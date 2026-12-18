# 🔬 ResearchMind — Multi-Agent AI Research Assistant

> An AI-powered research assistant that automates web research through a structured workflow: 
Search → Read → Write → Critique.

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
                    ___________________
```
✨ **Key Features**

🔎 **AI-Powered Web Research**

- Searches the web using the Tavily API.

- Retrieves relevant search results, titles, URLs, and snippets.

- Retrieves up to three search results per query.

🤖 **Multi-Stage AI Workflow**

- Two specialized agents handle web search and source reading.

- Two LLM chains handle report writing and evaluation.

- Each component has a clearly defined responsibility.

📖 **Webpage Content Extraction**

- Uses Requests to retrieve webpage content.

- Uses BeautifulSoup to parse HTML and extract readable text.

- Removes common irrelevant HTML elements before extracting content.

📝 **Automated Report Generation**

The Writer generates a structured report containing:

- Introduction

- Key Findings

- Conclusion

- Sources

🧐 **AI-Based Report Evaluation**

The Critic evaluates the generated report based on:

- Factual quality

- Clarity

- Completeness

- Structure

It provides a score out of 10, along with strengths, improvement suggestions, and a verdict.

The critique is an LLM-generated assessment, not independent verification of every factual claim.

📚 **Research History**

- Stores previous research topics and generated reports.

- Uses a local JSON file (research_history.json) for history storage.

🎨 **Interactive Streamlit Dashboard**

- Research topic input

- Pipeline execution status

- Research history

- Report display

- Source information and links

- Critic feedback and score

- Report export in Markdown and text formats


🛠️ **Tech Stack:**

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


🔄 **How It Works**

**Step 1 — Enter a Research Topic**

The user enters a research topic in the ResearchMind interface.

Example:

Artificial Intelligence in Healthcare

**Step 2 — Search Agent**

The Search Agent uses Tavily search tool to discover relevant web sources.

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

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

Verdict:
...

**Step 6 — Final Result**

The Streamlit application presents the generated report, source information, and critic feedback.

Users can also access previous research entries and export reports.

<img width="2940" height="1912" alt="image" src="https://github.com/user-attachments/assets/0026d24e-54b1-407a-95e6-d5537bc043a7" />

<img width="2940" height="1912" alt="image" src="https://github.com/user-attachments/assets/3caca141-15ad-43b4-b8b4-affb5151ffe2" />

<img width="2940" height="1912" alt="image" src="https://github.com/user-attachments/assets/9818ddac-0764-4645-9267-da5aeab600ed" />


📂 **Project Structure**

ResearchMind/
│
├── app.py                  # Streamlit user interface
│
├── agents.py               # Search & Reader agents + Writer & Critic chains
│
├── tools.py                # Tavily search and web scraping tools
│
├── pipeline.py             # Main research pipeline
│
├── requirements.txt        # Python dependencies
│
├── .gitignore              # Ignored files and secrets
│
└── README.md               # Project documentation


⚙️ **Installation & Setup**

**1. Clone the Repository**

git clone YOUR_GITHUB_REPO_URL
cd ResearchMind

**2. Create a Virtual Environment**

python -m venv .venv

Activate it:

**macOS / Linux**

source .venv/bin/activate

**Windows**

.venv\Scripts\activate

**3. Install Dependencies**

pip install -r requirements.txt

**4. Configure API Keys**

Create a .env file in the project root:

GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

⚠️ Never commit your .env file or API keys to GitHub.

**5. Run the Application**

streamlit run app.py

The application will open in your browser.

🔐 **Environment Variables**

ResearchMind requires the following API keys:

| Variable |	Purpose |
| GROQ_API_KEY |	Provides LLM inference through Groq |
| TAVILY_API_KEY | Provides web search capabilities |

For deployment, these keys are configured securely using Streamlit Secrets rather than being stored in the GitHub repository.

☁️ **Deployment**

ResearchMind is deployed on Streamlit Community Cloud.

The deployment workflow is:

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

The live application is available here:

👉 ResearchMind — Live Demo

🚀 **Future Improvements**

Some possible improvements for future versions include:

 Multiple-source research instead of a single source
 PDF and document research
 Citation generation
 Export reports as PDF
 More advanced source verification
 Research topic suggestions
 User authentication
 Database-backed research history
 More specialized research agents
 Improved report visualization
 
🎯 **Learning Outcomes**

Building ResearchMind helped explore practical concepts including:

Multi-agent AI systems
LangChain agent orchestration
LLM-powered applications
Prompt engineering
Web search API integration
Web scraping and HTML parsing
AI-generated content evaluation
Streamlit application development
API integration and environment variable management
Git & GitHub and Cloud deployment

👩‍💻 **Author**

**Aanya Verma**

B.Tech Computer Science & Engineering
IET Lucknow

**Connect**
💻 GitHub: https://github.com/Aanyaverma011
💼 LinkedIn: https://www.linkedin.com/in/aanya-verma-74a1872a3/

If you find ResearchMind useful or interesting, consider giving the repository a ⭐ on GitHub!




                    └──────────────────┘
