from urllib.parse import quote

import streamlit as st

import ui

ui.setup("Contact")

with ui.band("white"):
    ui.html(
        '<h1 class="contact-title">Contact <span class="or">Us</span></h1><div class="contact-line"></div>'
        '<div class="contact-band"><div class="c"><small>Get in Touch :</small>'
        f'<a href="mailto:{ui.CONTACT_EMAIL}">{ui.CONTACT_EMAIL}</a></div>'
        '<div class="or-dot">Or</div>'
        '<div class="c"><small>Find us on :</small>'
        f'<a href="{ui.GITHUB_URL}" target="_blank">github.com/Aanyaverma011</a></div></div>'
    )

with ui.band("gray"):
    ui.section_head("Send a message", 'We Would Love to <span class="uline">Hear From You</span>',
                    "Fill in the form and your email app will open with the message ready to send.")
    _l, mid, _r = st.columns([1, 2.2, 1])
    with mid:
        with st.form("contact_form", border=True):
            name = st.text_input("Your name")
            email = st.text_input("Your email")
            message = st.text_area("Message", height=150)
            sent = st.form_submit_button("Prepare message", use_container_width=True)
        if sent:
            if not (name.strip() and email.strip() and message.strip()):
                st.warning("Please fill in your name, email and message.")
            else:
                subject = quote(f"ResearchMind message from {name.strip()}")
                body = quote(f"{message.strip()}\n\nFrom: {name.strip()} <{email.strip()}>")
                st.success("Your message is ready.")
                ui.html(f'<a class="zbtn" href="mailto:{ui.CONTACT_EMAIL}?subject={subject}&body={body}">Open in your email app &rarr;</a>')

ui.render_footer()
