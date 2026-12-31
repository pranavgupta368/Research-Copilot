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

def test_overlap():
    doc = Document(id=1, text="abcdefghijklm", source="test", metadata={})
    with pytest.raises(ValueError,match="The size of overlap should not be zero"):
            chunker(doc,10,0)

@pytest.mark.parametrize("text, size, overlap, expected", [
    ("abcdefghijklmnopqrstuvwxy", 10, 3, ["abcdefghij", "hijklmnopq", "opqrstuvwx", "vwxy"]),
    ("abcdef", 3, 0, ["abc", "def"]),
    # your rows here
])
def test_chunk_texts(text, size, overlap, expected):
    doc = Document(id=1, text=text, source="test", metadata={})
    result = chunker(doc, size, overlap)
    assert [c.text for c in result] == expected