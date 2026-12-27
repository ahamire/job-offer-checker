from main import find_skills

def test_finds_skills():
    assert find_skills("We need Python and Azure") == ["python", "azure"]

def test_punctuation():
    assert find_skills("Python, Azure.") == ["python", "azure"]

def test_no_duplicates():
    assert find_skills("Python and python") == ["python"]