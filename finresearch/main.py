import requests
from finresearch.fetch import get_10k_filings,construct_filing_url,download_filing
from finresearch.clean import cleaning_text
from finresearch.models import Document
from finresearch.chunker import chunker

url = "https://data.sec.gov/submissions/CIK0000320193.json"
headers = {
    "User-Agent":"finresearch pranavgupta368@gmail.com"
}


response = requests.get(url,headers=headers)
response.raise_for_status()
print(response.status_code)
data = response.json()
cik = data["cik"]

record = get_10k_filings(data)
documents = []

for filing in record:
    fetch_url = construct_filing_url(cik,filing)

    docs = download_filing(fetch_url,headers)
    documents.append(docs.text)

text = cleaning_text(documents)

chunks = []

for chunk in text:
    doc = Document(
        id=1,
        text=chunk,
        source="mere baap ki dukaan",
        metadata={}
    )

    chunks.extend(chunker(doc,200,20))

print(len(chunks))

