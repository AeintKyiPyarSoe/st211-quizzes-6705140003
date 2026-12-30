import json
import pytest
from pathlib import Path

# test_cases.json is opened with a relative path, so it is only found when pytest runs from this folder.
# Skip the whole file when pytest runs from anywhere else (e.g. the repository root).
if Path.cwd().resolve() != Path(__file__).resolve().parent:
    pytest.skip(
        "test_cases.json uses a relative path: run pytest from data-driven-testing-from-external-files/",
        allow_module_level=True,
    )

def load_cases():
    with open('test_cases.json') as f:
        data = json.load(f) # read the JSON file and parse it into a Python object
    return [(case['input'], case['expected']) for case in data]

@pytest.mark.parametrize("text,expected", load_cases()) # loader runs once and returns a list of tuples for the test cases
def test_uppercase(text, expected):
    assert text.upper() == expected # only works for strings, so the last test case will fail
