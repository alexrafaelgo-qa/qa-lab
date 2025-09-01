# tests/ui/test_example.py
def test_title(page):
    page.goto("https://example.com")
    assert "Example Domain" in page.title()
