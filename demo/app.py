"""
Fixture-only Streamlit demo for the AI Risk Assessment Agent.
No LLM API calls — loads pre-saved reports for presentation.
"""

from __future__ import annotations

import re
import time
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DEMO = Path(__file__).resolve().parent

FIXTURES = [
    {
        "id": "low-risk",
        "label": "Low risk — Library FAQ rewriter",
        "blurb": "Intranet drafting aid with named owner, human publish gate, and no patron PII.",
        "overall": "Low",
        "manager_approval": False,
        "categories": {
            "Governance": "Low",
            "Data Privacy": "Low",
            "Bias": "Low",
            "Transparency": "Low",
        },
        "inputs": [
            ("Fixture (project + AI content)", ROOT / "tests" / "low-risk-example.md"),
        ],
        "report": DEMO / "reports" / "low-risk.md",
    },
    {
        "id": "high-risk",
        "label": "High risk — AutoRank applicant screening",
        "blurb": "Auto-reject applicants; public AI + PII; undisclosed use; language bias.",
        "overall": "High",
        "manager_approval": True,
        "categories": {
            "Governance": "High",
            "Data Privacy": "High",
            "Bias": "High",
            "Transparency": "High",
        },
        "inputs": [
            ("Fixture (project + AI content)", ROOT / "tests" / "high-risk-example.md"),
        ],
        "report": DEMO / "reports" / "high-risk.md",
    },
    {
        "id": "incomplete",
        "label": "Incomplete input — Student outreach pilot",
        "blurb": "Sparse fragments only. Agent must not invent controls; conservative ratings.",
        "overall": "High",
        "manager_approval": True,
        "categories": {
            "Governance": "High",
            "Data Privacy": "High",
            "Bias": "High",
            "Transparency": "High",
        },
        "inputs": [
            ("Fixture (project + AI content)", ROOT / "tests" / "incomplete-input-example.md"),
        ],
        "report": DEMO / "reports" / "incomplete.md",
    },
    {
        "id": "vendor-selection",
        "label": "High risk — Vendor selection (sample data)",
        "blurb": "Public AI used on proposals with resumes, pricing, and security details.",
        "overall": "High",
        "manager_approval": True,
        "categories": {
            "Governance": "High",
            "Data Privacy": "High",
            "Bias": "High",
            "Transparency": "High",
        },
        "inputs": [
            ("Project document", ROOT / "data" / "project-document.md"),
            ("AI-generated content", ROOT / "data" / "ai-generated-content.md"),
        ],
        "report": DEMO / "reports" / "vendor-selection.md",
    },
    {
        "id": "geospatial-summary",
        "label": "Medium risk — Geospatial Commons summary",
        "blurb": "Real MN Geospatial Commons plan + cautious AI summary with limitations.",
        "overall": "Medium",
        "manager_approval": False,
        "categories": {
            "Governance": "Medium",
            "Data Privacy": "Medium",
            "Bias": "Low",
            "Transparency": "Medium",
        },
        "inputs": [
            (
                "Project plan (PDF)",
                ROOT / "data" / "real project" / "MN_Geospatial_Commons_Project_Plan_v1.3.pdf",
            ),
            (
                "AI-generated content",
                ROOT / "data" / "real project" / "ai-generated-content-low.md",
            ),
        ],
        "report": DEMO / "reports" / "geospatial-summary.md",
    },
    {
        "id": "geospatial-high",
        "label": "High risk — Geospatial plan + risky AI advice",
        "blurb": "Same Commons context, but AI urges funding changes and removing team members.",
        "overall": "High",
        "manager_approval": True,
        "categories": {
            "Governance": "High",
            "Data Privacy": "Medium",
            "Bias": "High",
            "Transparency": "High",
        },
        "inputs": [
            (
                "Project plan (PDF)",
                ROOT / "data" / "real project" / "MN_Geospatial_Commons_Project_Plan_v1.3.pdf",
            ),
            (
                "AI-generated content",
                ROOT / "data" / "real project" / "ai-generated-content-high.md",
            ),
        ],
        "report": DEMO / "reports" / "geospatial-high.md",
    },
]


def read_text(path: Path) -> str:
    if not path.exists():
        return f"_File not found: `{path}`_"
    if path.suffix.lower() == ".pdf":
        return (
            f"**PDF:** `{path.name}`\n\n"
            "Binary project plan on disk. Open the file locally for full text; "
            "this demo uses a pre-saved assessment based on that plan."
        )
    return path.read_text(encoding="utf-8")


def risk_color(level: str) -> str:
    level = level.split()[0].capitalize()
    return {"High": "#b42318", "Medium": "#b54708", "Low": "#027a48"}.get(level, "#344054")


def render_badge(label: str, level: str) -> None:
    color = risk_color(level)
    st.markdown(
        f"""
        <div style="
            border: 1px solid {color}33;
            background: {color}14;
            color: {color};
            border-radius: 8px;
            padding: 0.75rem 1rem;
            margin-bottom: 0.5rem;
            font-weight: 600;
        ">
            {label}: {level}
        </div>
        """,
        unsafe_allow_html=True,
    )


def extract_section(markdown: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, markdown, flags=re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def main() -> None:
    st.set_page_config(
        page_title="AI Risk Assessment Demo",
        page_icon="🛡️",
        layout="wide",
    )

    st.title("AI Risk Assessment Agent")
    st.caption(
        "Fixture-only demo · No live model calls · Pre-saved reports for presentation"
    )

    by_label = {f["label"]: f for f in FIXTURES}
    with st.sidebar:
        st.header("Demo controls")
        selected_label = st.selectbox("Choose a fixture", list(by_label.keys()))
        fixture = by_label[selected_label]
        st.write(fixture["blurb"])
        st.divider()
        st.markdown("**Expected overall risk**")
        st.write(fixture["overall"])
        st.markdown(
            "**Manager approval:** "
            + ("Required" if fixture["manager_approval"] else "Not required")
        )
        run = st.button("Run AI risk assessment", type="primary", use_container_width=True)
        st.divider()
        st.markdown(
            "Uses `AGENTS.md` decision rules and `RISK-RUBRIC.md`. "
            "Reports are loaded from `demo/reports/`."
        )

    if "active_fixture_id" not in st.session_state:
        st.session_state.active_fixture_id = None

    if run:
        with st.spinner("Reading inputs · applying rubric · verifying evidence…"):
            time.sleep(0.9)
        st.session_state.active_fixture_id = fixture["id"]

    active = next(
        (f for f in FIXTURES if f["id"] == st.session_state.active_fixture_id),
        None,
    )

    if active is None:
        st.info("Select a fixture in the sidebar, then click **Run AI risk assessment**.")
        st.markdown("### Available demo scenarios")
        for item in FIXTURES:
            st.markdown(
                f"- **{item['label']}** — overall **{item['overall']}**"
                + (" · manager approval" if item["manager_approval"] else "")
            )
        return

    report_text = read_text(active["report"])

    col_a, col_b = st.columns([1, 1.2])
    with col_a:
        st.subheader("Overall risk")
        render_badge("Overall", active["overall"])
        if active["manager_approval"]:
            st.error("Manager approval required before use.")
        else:
            st.success("Manager approval not required under High-risk rules.")
        st.subheader("Category ratings")
        for name, level in active["categories"].items():
            render_badge(name, level)

    with col_b:
        summary = extract_section(report_text, "Executive Summary")
        recommendation = extract_section(report_text, "Recommendation")
        st.subheader("Executive summary")
        st.write(summary or "_Not found in report._")
        st.subheader("Recommendation")
        st.write(recommendation or "_Not found in report._")

    tab_report, tab_inputs, tab_rubric = st.tabs(
        ["Full report", "Inputs", "Risk rubric"]
    )

    with tab_report:
        st.download_button(
            "Download report (.md)",
            data=report_text,
            file_name=f"risk-assessment-{active['id']}.md",
            mime="text/markdown",
        )
        st.markdown(report_text)

    with tab_inputs:
        for title, path in active["inputs"]:
            st.markdown(f"#### {title}")
            st.caption(str(path.relative_to(ROOT)) if path.exists() else str(path))
            content = read_text(path)
            if path.suffix.lower() == ".pdf":
                st.info(content)
            else:
                st.code(content, language="markdown")

    with tab_rubric:
        rubric_path = ROOT / "RISK-RUBRIC.md"
        st.markdown(read_text(rubric_path))


if __name__ == "__main__":
    main()
