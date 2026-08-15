import streamlit as st

from gene_utils import get_gene_info
from pubmed_utils import get_pubmed_papers
from ai_utils import generate_gene_summary
from pdf_utils import extract_text_from_pdf

# =========================
# PAGE TITLE
# =========================

st.title("🧬 AI Biomedical Research Assistant")

# =========================
# PDF UPLOAD
# =========================

uploaded_file = st.file_uploader(
    "Upload Genetic Report (PDF)",
    type=["pdf"]
)

# =========================
# DEFAULT VALUES
# =========================

found_genes = []
gene_name = ""

# =========================
# PDF PROCESSING
# =========================

if uploaded_file:

    report_text = extract_text_from_pdf(uploaded_file)

    st.subheader("📄 Extracted Report")

    st.text_area(
        "Report Text",
        report_text,
        height=250
    )

    # Demo Gene Database
    KNOWN_GENES = [
        "BRCA1",
        "BRCA2",
        "TP53",
        "EGFR",
        "KRAS",
        "APOE",
        "MYC",
        "PTEN",
        "ALK",
        "BRAF"
    ]

    # Detect Genes
    for gene in KNOWN_GENES:
        if gene in report_text.upper():
            found_genes.append(gene)

    st.subheader("🧬 Detected Genes")

    if found_genes:

        st.success(", ".join(found_genes))

        gene_name = st.selectbox(
            "Select Detected Gene",
            found_genes
        )

    else:

        st.warning(
            "No known genes detected in report."
        )

        gene_name = st.text_input(
            "Enter Gene Name"
        )

# =========================
# MANUAL SEARCH
# =========================

else:

    gene_name = st.text_input(
        "Enter Gene Name"
    )

# =========================
# SEARCH BUTTON
# =========================

if st.button("🔍 Search"):

    if not gene_name:

        st.error(
            "Please enter or select a gene."
        )

    else:

        with st.spinner(
            "Fetching Gene Information..."
        ):

            gene_info = get_gene_info(
                gene_name
            )

        if gene_info:

            # =========================
            # GENE INFO
            # =========================

            st.subheader(
                "🧬 Gene Information"
            )

            st.write(
                "Gene Name:",
                gene_info["gene_name"]
            )

            st.write(
                "Gene ID:",
                gene_info["gene_id"]
            )

            # =========================
            # PUBMED PAPERS
            # =========================

            with st.spinner(
                "Searching PubMed..."
            ):

                papers = get_pubmed_papers(
                    gene_name
                )

            st.subheader(
                "📚 Top Research Papers"
            )

            if papers:

                for i, paper in enumerate(
                    papers,
                    1
                ):
                    st.write(
                        f"{i}. {paper}"
                    )

            else:

                st.warning(
                    "No papers found."
                )

            # =========================
            # AI ANALYSIS
            # =========================

            st.subheader(
                "🤖 AI Biomedical Analysis"
            )

            with st.spinner(
                "Generating AI Insights..."
            ):

                analysis = generate_gene_summary(
                    gene_name,
                    papers
                )

            st.markdown(
                analysis
            )

        else:

            st.error(
                "Gene not found."
            )