import requests

def get_10k_filings(data):
    response = data["filings"]["recent"]

    dic = []
    for i,form in enumerate(response["form"]):
        if form == "10-K":
            dic.append({
                "filing_date":response["filingDate"][i],
                 "accession_number":response["accessionNumber"][i], 
                 "primary_document": response["primaryDocument"][i]
            })

    return dic[:3]


def construct_filing_url(cik,filing):
    cik = cik.lstrip("0")
    accession = filing["accession_number"]
    accession = accession.replace("-","")
    document = filing["primary_document"]

    url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession}/{document}"

    return url


def download_filing(fetch_url,headers):
    fetch_response = requests.get(
        fetch_url,
        headers=headers,
        timeout=10
    )

    return fetch_response
