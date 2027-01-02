from bs4 import BeautifulSoup

def cleaning_text(documents):
    cleaned_text = []

    for docs in documents:
        soup = BeautifulSoup(docs,"html.parser")
        text = soup.get_text(separator="\n",strip=True)

        cleaned_text.append(text)

    return cleaned_text