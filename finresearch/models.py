from typing import Annotated
from pydantic import BaseModel, AfterValidator

def text_check(text:str) -> str:
    value = text.strip()
    if not value:
        raise ValueError("Give some text first")
    return value

class Chunk(BaseModel):
    doc_id:int
    index:int
    text:str

class Document(BaseModel):
    id:int
    text: Annotated[str,AfterValidator(text_check)]
    source:str
    metadata:dict