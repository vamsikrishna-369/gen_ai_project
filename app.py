import streamlit as st
import tempfile
import os

from utils.pdf_report import generate_pdf
from nlp.text_extractor import extract_text
from nlp.clause_extractor import extract_clauses
from nlp.contract_classifier import classify_contract
from nlp.language_detector import detect_language
from nlp.ner import extract_entities
from nlp.obligation_detector import classify_clause_type
from risk.risk_rules import detect_risk
from risk.risk_scoring import risk_score
from llm.explainer import explain_clause
from audit_logs.logger import write_audit_log


# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="GenAI Legal Assistant",
    layout="wide",
    page_icon="📜"
)


# ------------------ HELPER ------------------
def shorten_text(text, limit=450):
    return text[:limit] + "..." if len(text) > limit else text


# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

body {
    background-color: #f8f9fa;
}

.main-title {
    font-size: 36px;
    font-weight: 700;
    color: #111827;
    letter-spacing: -0.02em;
}

.sub-text {
    color: #6b7280;
    font-size: 16px;
}

.card {
    background-color: #ffffff;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.06);
    margin-bottom: 24px;
}

.badge-low {
    background-color: #dcfce7;
    color: #166534;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 13px;
}

.badge-medium {
    background-color: #fef3c7;
    color: #92400e;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 13px;
}

.badge-high {
    background-color: #fee2e2;
    color: #991b1b;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 13px;
}

.meta {
    font-size: 13px;
    color: #6b7280;
    margin-top: 8px;
}

.entity {
    background: #eef2ff;
    padding: 4px 10px;
    border-radius: 8px;
    font-size: 13px;
    margin-right: 6px;
    display: inline-block;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)


# ------------------ SIDEBAR ------------------
with st.sidebar:
    st.markdown("## 📂 Contract Upload")
    uploaded_file = st.file_uploader(
        "Upload contract document",
        type=["txt", "docx", "pdf"]
    )

    st.markdown("---")
    st.markdown("### ⚖️ About")
    st.write(
        "AI-powered legal assistant for **Indian SMEs** to analyze "
        "contracts, detect risks, and explain clauses."
    )


# ------------------ HEADER ------------------
st.markdown('<div class="main-title">📜 GenAI Legal Assistant</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-text">Smart Contract Risk Analysis & Clause Explanation</div>',
    unsafe_allow_html=True
)
st.markdown("---")


# ------------------ MAIN LOGIC ------------------
if uploaded_file:
    with st.spinner("🔍 Analyzing contract..."):
        text = extract_text(uploaded_file)
        language = detect_language(text)
        contract_type = classify_contract(text)
        clauses = extract_clauses(text)

    # ------------------ SUMMARY ------------------
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Detected Language", language.upper())
    with col2:
        st.metric("Contract Type", contract_type)

    st.markdown("---")

    audit_data = []

    # ------------------ CLAUSE ANALYSIS ------------------
    for i, clause in enumerate(clauses[:5]):
        level, _ = detect_risk(clause)
        score = risk_score(level)
        clause_type = classify_clause_type(clause)

        badge_class = {
            "Low": "badge-low",
            "Medium": "badge-medium",
            "High": "badge-high"
        }.get(level, "badge-low")

        st.markdown(f"""
        <div class="card">
            <h4>Clause {i+1}</h4>
            <p>{shorten_text(clause)}</p>
            <span class="{badge_class}">{level} Risk</span>
            <div class="meta">
                Clause Type: <strong>{clause_type}</strong> &nbsp; | &nbsp;
                Risk Score: <strong>{score}</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("📄 View full clause"):
            st.write(clause)

        if level in ["Medium", "High"]:
            with st.expander("🤖 AI Legal Explanation"):
                st.write(explain_clause(clause))

        entities = extract_entities(clause)
        if entities:
            st.markdown("**🧩 Key Entities**")
            for ent in sorted(set(e["text"] for e in entities)):
                st.markdown(
                    f"<span class='entity'>{ent}</span>",
                    unsafe_allow_html=True
                )

        audit_data.append({
            "clause": clause,
            "risk": level,
            "score": score,
            "type": clause_type
        })

    # ------------------ AUDIT LOG ------------------
    write_audit_log(audit_data)

    st.success("✅ Contract analysis completed successfully.")

    # ------------------ PDF EXPORT ------------------
    st.markdown("---")
    st.subheader("📥 Export Contract Report")

    if st.button("Generate PDF Report"):
        with st.spinner("📄 Generating PDF..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                generate_pdf(
                    file_path=tmp.name,
                    contract_type=contract_type,
                    language=language,
                    audit_data=audit_data
                )
                pdf_path = tmp.name

        with open(pdf_path, "rb") as pdf:
            st.download_button(
                label="⬇️ Download PDF",
                data=pdf,
                file_name="contract_risk_report.pdf",
                mime="application/pdf"
            )

        os.remove(pdf_path)
