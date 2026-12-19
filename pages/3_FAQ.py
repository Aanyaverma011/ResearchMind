import streamlit as st

import ui

ui.setup("FAQ")

ui.page_title(
    "Help centre",
    'Frequently Asked <span class="uline">Questions</span>',
    "Everything you need to know about how ResearchMind finds, reads, writes and reviews.",
)

categories = []
for category, _q, _a in ui.FAQS:
    if category not in categories:
        categories.append(category)

with ui.band("white"):
    for category in categories:
        ui.html(f'<div class="left-title" style="font-size:1.5rem;margin-top:1.4rem">{category}</div>')
        for cat, question, answer in ui.FAQS:
            if cat == category:
                with st.expander(question):
                    st.write(answer)

with ui.band("gray"):
    ui.html(
        '<div class="cta"><div class="mid" style="margin-bottom:1.2rem">Still have a question?</div>'
        '<a class="zbtn orange" href="Contact" target="_self">Contact Us &rarr;</a></div>'
    )

ui.render_footer()
