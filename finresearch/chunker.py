from models import Chunk

def chunker(docs,size,overlap):
    index = 1
    chunks = []

    for i in range(0,len(docs),size-overlap):
        val = Chunk(doc_id=index,index=index,text=docs[i:i+size])

        chunks.append(val)
        index = index + 1

    return chunks