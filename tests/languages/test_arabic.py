# The following tests were provided by ChatGPT @model{ChatGPT5.1}:

from source import text_util as tu

def test_clean_text_arabic_basic():
    text = "في السوق اليوم ارتفاع كبير"
    cleaned = tu.clean_text(text, lang="arabic")
    assert "في" not in cleaned  # stopword removed
    assert isinstance(cleaned, str)
    assert len(cleaned) > 0


def test_clean_file_returns_list(tmp_path):
    # Create a minimal fake JSON input
    data = [{"title": "السوق يرتفع اليوم"}]
    input_file = tmp_path / "input.json"
    input_file.write_text(
        '[{"title": "السوق يرتفع اليوم"}]',
        encoding="utf-8"
    )

    output_file = tmp_path / "output.jsonl"

    result = tu.clean_file(
        in_path=str(input_file),
        json_path="title",
        out_path=str(output_file),
        lang="arabic"
    )

    assert isinstance(result, list)
    assert len(result) == 1
    assert "cleaned" in result[0]
