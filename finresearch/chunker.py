from finresearch.models import Chunk

def chunker(doc,size,overlap):
    if overlap >= size:
        raise ValueError("Overlap size is bigger than the actual size")
    if overlap < 0 or size <= 0:
        raise ValueError("The overlap or size should not be lessar than zero")

    index = 1
    chunks = []

    for i in range(0,len(doc.text),size-overlap):
        val = Chunk(doc_id=doc.id,index=index,text=doc.text[i:i+size])

        chunks.append(val)
        index = index + 1

    return chunks