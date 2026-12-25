import re
import time

import streamlit as st

import ui

ui.setup("ResearchMind")  # must run before any other Streamlit call


# ============================================================
# BACKEND IMPORTS
# ============================================================

from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def extract_score(text):
    """Extract critic score such as 8/10."""
    if not text:
        return None

    patterns = [
        r"score\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*/\s*10",
        r"(\d+(?:\.\d+)?)\s*/\s*10",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1))
    return None


def extract_sources(text):
    """Extract source URLs from search output."""
    if not text:
        return []

    sources = []

    # Title + URL format
    pattern1 = re.compile(
        r"Title:\s*(.*?)\s*URL:\s*(https?://[^\s)\]]+)",
        re.IGNORECASE | re.DOTALL,
    )
    for title, url in pattern1.findall(text):
        sources.append({"title": title.strip(), "url": url.rstrip(".,;")})

    # Markdown links
    pattern2 = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
    for title, url in pattern2.findall(text):
        url = url.rstrip(".,;")
        if not any(s["url"] == url for s in sources):
            sources.append({"title": title.strip(), "url": url})

    # Raw URLs
    if not sources:
        for url in re.findall(r"https?://[^\s)\]]+", text):
            url = url.rstrip(".,;")
            if not any(s["url"] == url for s in sources):
                sources.append({"title": url, "url": url})

    return sources


# ============================================================
# HERO
# ============================================================

# A category / topic card on the page links here with ?topic=...
_topic_from_link = st.query_params.get("topic")
if _topic_from_link:
    st.session_state.pending_topic = _topic_from_link
    st.query_params.clear()

# Apply a topic picked from a quick-topic button, a card or the history list
if st.session_state.pending_topic is not None:
    st.session_state.topic_input = st.session_state.pending_topic
    st.session_state.pending_topic = None
elif "topic_input" not in st.session_state:
    st.session_state.topic_input = st.session_state.current_topic

with ui.band("hero"):
    left, right = st.columns([1.15, 1], gap="large", vertical_alignment="center")
    with left:
        ui.html(
            '<div class="dots" style="left:-60px;top:20px"></div>'
            '<h1 class="hero-title">Where Questions <span class="or">Meet Answers</span> with ResearchMind</h1>'
            '<div class="hero-text">Search. Read. Write. Critique. Ask any question and let two AI agents and two chains turn it into a structured, reviewed research report in minutes.'
            'gather sources, and get a structured, reviewed research report in minutes.</div>'
            '<a class="zbtn" href="#start-research" target="_self">Start Research &rarr;</a>'
        )
    with right:
        ui.html(
            '<div class="hero-art"><div class="dots" style="right:-10px;top:60px"></div><div class="arch"></div>'
            '<svg class="wave" width="90" height="36" viewBox="0 0 90 36" fill="none" stroke="#52b29a" stroke-width="2">'
            '<path d="M2 8q10-8 20 0t20 0 20 0 20 0M2 18q10-8 20 0t20 0 20 0 20 0M2 28q10-8 20 0t20 0 20 0 20 0"/></svg>'
            '<div class="blob"></div>'
            '<div class="doc"><i class="h"></i><i></i><i class="m"></i><i></i><i class="s"></i><i class="m"></i>'
            '<div class="chips"><span>3 sources</span><span>Critic scored</span></div></div>'
            '<div class="float"><b class="t">Your Research Team</b><div class="row"><div class="avs">'
            '<span style="background:#2f9e87">S</span><span style="background:#e8601c">R</span>'
            '<span style="background:#7c5ce0">W</span><span style="background:#c95a6b">C</span></div>'
            '<div><div class="num">2+2</div><div class="lbl">Agents &amp; Chains</div></div></div></div></div>'
        )

with ui.band("white"):
    ui.html('<div id="start-research"></div>')
    ui.section_head("AI research assistant", 'Start a New <span class="uline">Research Task</span>',
                    "What should ResearchMind investigate?")
    _l, mid, _r = st.columns([0.6, 3, 0.6])
    with mid:
        with ui.box("inputbox"):
            topic = st.text_input(
                "Research topic",
                placeholder="e.g. How are AI agents changing software development?",
                key="topic_input",
                label_visibility="collapsed",
            )
            run_button = st.button("Start Research", type="primary", use_container_width=True)

            st.caption("Quick topics")
            quick1, quick2, quick3 = st.columns(3)
            with quick1:
                if st.button("LLM Agents", use_container_width=True):
                    st.session_state.pending_topic = "LLM agents in 2026"
                    st.rerun()
            with quick2:
                if st.button("CRISPR", use_container_width=True):
                    st.session_state.pending_topic = "Recent CRISPR gene editing breakthroughs"
                    st.rerun()
            with quick3:
                if st.button("Fusion Energy", use_container_width=True):
                    st.session_state.pending_topic = "Recent progress in fusion energy"
                    st.rerun()


# ============================================================
# RUN PIPELINE
# ============================================================

if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic first.")
        st.stop()

    topic_value = topic.strip()
    start_time = time.perf_counter()
    results = {}

    with st.status("ResearchMind is working...", expanded=True) as status:

        # ---------- STEP 1: SEARCH AGENT ----------
        st.write("**Search Agent** — searching for recent and reliable sources...")
        try:
            search_agent = build_search_agent()
            search_result = search_agent.invoke(
                {
                    "messages": [
                        (
                            "user",
                            f"""
Find recent and reliable information about:

{topic_value}

Search only once and return the 3 most useful sources.
""",
                        )
                    ]
                }
            )
            search_content = search_result["messages"][-1].content
            results["search"] = str(search_content)[:3500]
            st.write("✓ Search Agent completed")

        except Exception as e:
            st.error(f"Search Agent failed: {e}")
            status.update(label="Research failed", state="error")
            st.stop()

        # ---------- STEP 2: READER AGENT ----------
        st.write("**Reader Agent** — reading the most relevant source...")
        try:
            reader_agent = build_reader_agent()

            reader_prompt = f"""
Topic:
{topic_value}

Search results:
{results["search"][:3000]}

Choose ONE relevant URL from the search results.

Scrape that URL once.

Return only the important factual information.
"""
            reader_result = reader_agent.invoke(
                {"messages": [("user", reader_prompt)]}
            )
            reader_content = reader_result["messages"][-1].content
            results["reader"] = str(reader_content)[:4500]
            st.write("✓ Reader Agent completed")

        except Exception as e:
            st.error(f"Reader Agent failed: {e}")
            status.update(label="Research failed", state="error")
            st.stop()

        # ---------- STEP 3: WRITER ----------
        st.write("**Writer Chain** — creating your research report...")
        try:
            research_combined = (
                "SEARCH RESULTS:\n"
                + results["search"][:2500]
                + "\n\n"
                + "SCRAPED RESEARCH:\n"
                + results["reader"][:4000]
            )
            writer_result = writer_chain.invoke(
                {"topic": topic_value, "research": research_combined}
            )
            results["writer"] = str(writer_result)
            st.write("✓ Writer Chain completed")

        except Exception as e:
            st.error(f"Writer Chain failed: {e}")
            status.update(label="Research failed", state="error")
            st.stop()

        # ---------- STEP 4: CRITIC ----------
        st.write("**Critic Chain** — checking report quality...")
        try:
            critic_result = critic_chain.invoke(
                {"report": results["writer"][:5000]}
            )
            results["critic"] = str(critic_result)
            st.write("✓ Critic Chain completed")

        except Exception as e:
            st.error(f"Critic Chain failed: {e}")
            status.update(label="Research failed", state="error")
            st.stop()

        elapsed = time.perf_counter() - start_time

        status.update(
            label="Research completed successfully",
            state="complete",
            expanded=False,
        )

    # ---------- SAVE RESULT + HISTORY ----------
    st.session_state.results = results
    st.session_state.research_time = elapsed
    st.session_state.current_topic = topic_value

    st.session_state.history.append(
        {"topic": topic_value, "results": results, "time": elapsed}
    )
    st.session_state.history = st.session_state.history[-5:]  # keep latest five
    ui.save_history(st.session_state.history)

    st.rerun()  # refresh so the sidebar history shows the new entry


# ============================================================
# RESULTS
# ============================================================

results = st.session_state.results

if results:

    st.divider()

    header_col, badge_col = st.columns([0.78, 0.22])

    with header_col:
        st.markdown("## Research Report")
        st.caption("Research completed for: " + st.session_state.current_topic)

    with badge_col:
        st.success("Complete")

    sources = extract_sources(results.get("search", ""))
    score = extract_score(results.get("critic", ""))

    metric1, metric2, metric3, metric4 = st.columns(4)

    with metric1:
        st.metric("Sources", len(sources))
    with metric2:
        st.metric("Agents & Chains", "2+2")
    with metric3:
        st.metric("Research Time", f"{st.session_state.research_time:.1f}s")
    with metric4:
        st.metric("Critic Score", f"{score:g}/10" if score is not None else "—")

    # ---------- REPORT ----------
    st.markdown("### Report")

    if "writer" in results:

        with ui.box():
            st.markdown(results["writer"])

        st.write("")

        download_col1, download_col2, _empty = st.columns([1.3, 1.1, 2.6])

        with download_col1:
            st.download_button(
                "Download Markdown",
                data=results["writer"],
                file_name="researchmind_report.md",
                mime="text/markdown",
                use_container_width=True,
            )

        with download_col2:
            plain_text = re.sub(r"[#*_`]", "", results["writer"])
            st.download_button(
                "Download Text",
                data=plain_text,
                file_name="researchmind_report.txt",
                mime="text/plain",
                use_container_width=True,
            )

    # ---------- SOURCES ----------
    st.markdown("### Sources")

    if sources:
        for index, source in enumerate(sources, start=1):
            with ui.box():
                st.markdown(f"**{index:02d}  [{source['title']}]({source['url']})**")
                st.caption(source["url"])
    else:
        st.caption("No source URLs could be extracted from the search response.")

    # ---------- CRITIC REVIEW ----------
    if "critic" in results:
        st.markdown("### Critical Review")
        with ui.box():
            st.markdown(results["critic"])


# ============================================================
# LANDING SECTIONS + FOOTER
# ============================================================

ui.render_home_sections()
ui.render_footer()
