import requests


def get_gene_info(gene_name):

    search_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        f"esearch.fcgi?db=gene&term={gene_name}[Gene]&retmode=json"
    )

    search_data = requests.get(search_url).json()

    ids = search_data["esearchresult"]["idlist"]

    if not ids:
        return None

    gene_id = ids[0]

    return {
        "gene_name": gene_name,
        "gene_id": gene_id
    }