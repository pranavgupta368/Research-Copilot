from finresearch.models import Chunk
from finresearch.models import Document

def chunker(doc,size,overlap):
    if overlap >= size:
        raise ValueError("Overlap size is bigger than the actual size")
    if overlap == 0:
        raise ValueError("The size of overlap should not be zero")

    index = 1
    chunks = []

    for i in range(0,len(doc.text),size-overlap):
        val = Chunk(doc_id=doc.id,index=index,text=doc.text[i:i+size])

        chunks.append(val)
        index = index + 1

    return chunks