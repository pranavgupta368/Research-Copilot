from finresearch.chunker import chunker
from finresearch.models import Document
import pytest

def test_chunks_25_letters():
    doc = Document(id=1, text="abcdefghijklmnopqrstuvwxy", source="test", metadata={})
    result = chunker(doc, 10, 3)
    assert [c.text for c in result] == ["abcdefghij", "hijklmnopq", "opqrstuvwx", "vwxy"]

def test_overlap_bigger():
    doc = Document(id=1, text="abcdefghijklm", source="test", metadata={})
    with pytest.raises(ValueError,match="Overlap size is bigger than the actual size"):
        chunker(doc,10,12)

def test_overlap_size():
    doc = Document(id=1, text="abcdefghijklm", source="test", metadata={})
    with pytest.raises(ValueError,match="The overlap or size should not be lessar than zero"):
        chunker(doc,0,4)

@pytest.mark.parametrize("text, size, overlap, expected", [
    ("abcdefghijklmnopqrstuvwxy", 10, 3, ["abcdefghij", "hijklmnopq", "opqrstuvwx", "vwxy"]),
    ("abcdef", 3, 0, ["abc", "def"]),
])
def test_chunk_texts(text, size, overlap, expected):
    doc = Document(id=1, text=text, source="test", metadata={})
    result = chunker(doc, size, overlap)
    assert [c.text for c in result] == expected