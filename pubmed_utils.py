import requests


def get_pubmed_papers(gene_name):

    search_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        f"esearch.fcgi?db=pubmed&term={gene_name}&retmax=10&retmode=json"
    )

    data = requests.get(search_url).json()

    ids = data["esearchresult"]["idlist"]

    if not ids:
        return []

    id_string = ",".join(ids)

    fetch_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        f"esummary.fcgi?db=pubmed&id={id_string}&retmode=json"
    )

    summaries = requests.get(fetch_url).json()

    papers = []

    for pid in ids:
        papers.append(
            summaries["result"][pid]["title"]
        )

    return papers