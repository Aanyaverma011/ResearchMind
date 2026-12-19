import streamlit as st

import ui

ui.setup("About")

ui.page_title(
    "About the project",
    'Research Made <span class="uline">Faster and Clearer</span>',
    "ResearchMind automates the slow parts of research, searching, reading and organizing, "
    "so you can spend your time thinking.",
)

with ui.band("white"):
    left, right = st.columns([1.5, 1], gap="large")
    with left:
        with ui.box():
            ui.html('<div class="card-name">Our idea</div>')
            st.write(
                "Good research takes hours of searching, opening tabs, reading and note-taking. "
                "ResearchMind gives each of those jobs to a specialized AI agent or chain. They work in order, "
                "pass their results along, and a final critic checks the finished report."
            )
            st.write("The result is a structured, source-linked report you can read in minutes, download, and verify.")
    with right:
        with ui.box():
            ui.html(
                '<div class="card-name">At a glance</div><ul class="ticks"><li>2 agents + 2 chains</li>'
                "<li>3 sources per report</li><li>Markdown and text export</li><li>Last 5 reports saved in the sidebar</li></ul>"
            )

with ui.band("gray"):
    ui.section_head("Technology", 'The Tools Behind <span class="uline">ResearchMind</span>')
    stack = [
        ("Streamlit", "The web interface you are using now."),
        ("LangChain", "Connects prompts, models and tools into agents and chains."),
        ("Groq", "Serves the language models that write and review."),
        ("Tavily", "Web search built for AI agents."),
        ("Python", "The language everything is written in."),
        ("BeautifulSoup", "Reads and cleans the text of web pages."),
    ]
    for row in (stack[:3], stack[3:]):
        for column, (name, text) in zip(st.columns(3, gap="medium"), row):
            with column:
                with ui.box():
                    ui.html(f'<div style="min-height:70px"><div class="card-title">{name}</div><div class="card-text">{text}</div></div>')

ui.render_footer()
