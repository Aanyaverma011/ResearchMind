import streamlit as st

import ui

ui.setup("How It Works")

ui.page_title(
    "How it works",
    'From Question to Report in <span class="uline">Four Steps</span>',
    "ResearchMind uses two AI agents and two LLM chains. Each one does a single job well "
    "and hands its result to the next.",
)

steps = [
    ("1  Search", "Search Agent",
     "Takes your topic and runs a web search for recent, reliable pages.",
     ["Uses the Tavily search service to find current pages.",
      "Searches once and keeps the 3 most useful sources.",
      "These sources appear in the Sources list of your report."],
     "A short list of 3 sources with titles and links."),
    ("2  Read", "Reader Agent",
     "Chooses the most relevant source and reads the whole page.",
     ["Picks one URL from the search results.",
      "Reads the page text with Python and BeautifulSoup.",
      "Keeps only the important factual information."],
     "Clean, factual notes taken from the page."),
    ("3  Write", "Writer Chain",
     "Combines the search results and the notes into a structured report.",
     ["Runs a LangChain prompt on a language model served through Groq.",
      "Produces a readable report with headings and key points.",
      "You can download it as Markdown or plain text."],
     "A finished research report."),
    ("4  Critique", "Critic Chain",
     "Reads the finished report like a reviewer and gives honest feedback.",
     ["Rates the report out of 10 for clarity, structure and completeness.",
      "Lists strengths and weaknesses.",
      "The score appears next to your report."],
     "A score and a written critical review."),
]

with ui.band("white"):
    tabs = st.tabs([s[0] for s in steps])
    for tab, (_t, name, what, details, out) in zip(tabs, steps):
        with tab:
            with ui.box():
                left, right = st.columns([1.5, 1], gap="large")
                with left:
                    items = "".join(f"<li>{d}</li>" for d in details)
                    ui.html(
                        f'<div class="card-name">{name}</div>'
                        f'<div class="card-text" style="font-size:1rem">{what}</div>'
                        f'<ul class="ticks">{items}</ul>'
                    )
                with right:
                    ui.html(f'<div class="tag">What it produces</div><div class="card-title" style="margin-top:8px">{out}</div>')

with ui.band("gray"):
    ui.section_head("Good to know", 'Tips for <span class="uline">Better Reports</span>')
    tips = [
        ("Be specific", "“Recent CRISPR gene editing breakthroughs” works better than just “CRISPR”."),
        ("Add a time frame", "Words like “2026” or “recent” help the search agent find fresh pages."),
        ("Check the sources", "Open the linked pages to confirm any fact that matters to you."),
    ]
    for column, (title, text) in zip(st.columns(3, gap="medium"), tips):
        with column:
            with ui.box():
                ui.html(f'<div style="min-height:90px"><div class="card-title">{title}</div><div class="card-text">{text}</div></div>')
    st.write("")
    a, b, _ = st.columns([1, 1, 2])
    with a:
        st.page_link(ui.PAGE_HOME, label="Start a research task →")
    with b:
        st.page_link(ui.PAGE_FAQ, label="Read the FAQ →")

ui.render_footer()
