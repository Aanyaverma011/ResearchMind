import streamlit as st

import ui

ui.setup("About Us")

ui.page_title(
    "About ResearchMind",
    "Where Questions Meet Answers",
    "Learn who we are, what we stand for, and how we help people research faster.",
)

with ui.band("white"):
    ui.html(
        f'<div class="mcard"><h3>{ui.icon(ui.ICONS["rocket"], "#e8601c", 34)} Our Mission</h3>'
        "<p>ResearchMind is a multi-agent research assistant where a question goes in and a sourced, reviewed "
        "report comes out. We believe great research happens when questions meet answers — without borders, "
        "without friction.</p>"
        "<p>Students get structured first drafts. Professionals get fast overviews. Everyone gets sources to "
        "verify. That is the future of research we are building.</p></div>"
        '<div class="s3">'
        f'<div>{ui.icon(ui.ICONS["users"], "#e8601c", 30)}<div class="n">2+2</div><div class="l">AI Agents &amp; Chains</div></div>'
        f'<div>{ui.icon(ui.ICONS["briefcase"], "#e8601c", 30)}<div class="n">3</div><div class="l">Sources per Report</div></div>'
        f'<div>{ui.icon(ui.ICONS["check"], "#e8601c", 30)}<div class="n">10</div><div class="l">Point Critic Score</div></div></div>'
        '<div class="s2">'
        f'<div class="mcard"><h3>{ui.icon(ui.ICONS["book"], "#e8601c", 28)} For Students</h3>'
        "<p>Type a topic, get a structured report with an introduction, key findings, a conclusion and linked "
        "sources — a strong starting point for any assignment.</p></div>"
        f'<div class="mcard"><h3>{ui.icon(ui.ICONS["monitor"], "#e8601c", 28)} For Professionals</h3>'
        "<p>Scan a new field in minutes, download the report as Markdown or text, and open the sources to "
        "verify what matters — all from one simple screen.</p></div></div>"
    )

with ui.band("gray"):
    ui.section_head("The builder", 'Meet the <span class="uline">Creator</span>')
    ui.html(
        '<div class="mcard" style="max-width:760px;margin:0 auto;text-align:center">'
        '<h3 style="justify-content:center">Aanya Verma</h3>'
        "<p>B.Tech Computer Science &amp; Engineering, IET Lucknow. ResearchMind was built to explore multi-agent AI "
        "systems, LangChain orchestration and real-world web research.</p><br>"
        f'<a class="zbtn orange" href="{ui.GITHUB_URL}" target="_blank">GitHub</a> &nbsp; '
        f'<a class="zbtn" href="{ui.LINKEDIN_URL}" target="_blank">LinkedIn</a></div>'
    )

ui.render_footer()
