"""
Tests for the prompts module.
"""
from src.mupdf_tool.prompts import get_prompt


def test_get_prompt_english():
    """Test that English prompt is returned correctly."""
    prompt = get_prompt("en")
    assert "structured English notes" in prompt
    assert "Translate all text to English" in prompt


def test_get_prompt_persian():
    """Test that Persian prompt is returned correctly."""
    prompt = get_prompt("fa")
    assert "structured Persian notes" in prompt
    assert "Convert all text to Persian" in prompt


def test_get_prompt_default():
    """Test that default (English) prompt is returned when no language specified."""
    prompt = get_prompt()
    assert "structured English notes" in prompt
    assert "Translate all text to English" in prompt


def test_get_prompt_case_insensitive():
    """Test that language codes are handled case-insensitively."""
    prompt_en = get_prompt("EN")
    assert "structured English notes" in prompt_en
    
    prompt_fa = get_prompt("FA")
    assert "structured Persian notes" in prompt_fa


if __name__ == "__main__":
    test_get_prompt_english()
    test_get_prompt_persian()
    test_get_prompt_default()
    test_get_prompt_case_insensitive()
    print("All prompt tests passed!")