import requests

def generate_gene_summary(gene_name, papers):

    paper_text = ""

    for paper in papers[:5]:
        paper_text += f"""
Title: {paper['title']}
Abstract: {paper['abstract']}
"""

    prompt = f"""
You are a Biomedical Research Assistant.

Gene: {gene_name}

Research Papers:
{paper_text}

Generate:

1. Gene Function
2. Associated Diseases
3. Clinical Significance
4. Current Research Trends
5. Future Research Directions

Use clear scientific language.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma3:4b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]