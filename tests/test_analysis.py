import pandas as pd
import pytest

from school_feedback.analysis import (
    analyse_feedback, assign_themes, load_feedback, normalize_text, tokenize,
)


def test_normalization_lowercases_and_removes_punctuation():
    assert normalize_text("  DIRTY Toilets!!!  ") == "dirty toilets"


def test_tokenize_removes_common_noise():
    assert tokenize("The toilets are dirty and need cleaning") == ["toilets", "dirty", "cleaning"]


def test_theme_matching_can_return_multiple_themes():
    assert assign_themes(["dirty", "toilets", "soap", "bus"]) == ["Sanitation", "Transport"]


def test_load_feedback_requires_comment_column():
    with pytest.raises(ValueError, match="comment"):
        load_feedback(pd.DataFrame({"message": ["hello"]}))


def test_analysis_counts_empty_noise_and_themes():
    frame = pd.DataFrame({"comment": [
        "The toilets are dirty and need cleaning",
        "The school bus arrives late every day",
        "",
        "asdf",
    ]})
    result = analyse_feedback(frame)
    assert result["total_rows"] == 4
    assert result["usable_comments"] == 2
    assert result["empty_comments"] == 1
    assert result["noise_comments"] == 1
    counts = {item["theme"]: item["count"] for item in result["themes"]}
    assert counts["Sanitation"] == 1
    assert counts["Transport"] == 1


def test_one_comment_can_match_more_than_one_theme():
    frame = pd.DataFrame({"comment": ["The bus was late and the food was cold"]})
    result = analyse_feedback(frame)
    counts = {item["theme"]: item["count"] for item in result["themes"]}
    assert counts["Transport"] == 1
    assert counts["Food"] == 1
