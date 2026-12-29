from typing import Annotated
from pydantic import BaseModel, AfterValidator

def textCheck(text:str) -> str:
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
    text: Annotated[str,AfterValidator(textCheck)]
    source:str
    meta:dict