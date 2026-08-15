import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:4b"


def generate_gene_summary(gene_name, papers):
    prompt = f"""
You are a Biomedical Research Assistant.

Gene: {gene_name}

Research Papers:
{papers}

Provide:

1. Gene Function
2. Disease Associations
3. Current Research Trends
4. Clinical Significance
5. Future Research Opportunities

Use professional scientific language.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    return response.json()["response"]