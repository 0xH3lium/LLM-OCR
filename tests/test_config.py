"""
Basic tests for MuPDF Tool.
"""
import pytest
from pathlib import Path

from src.mupdf_tool.config import Config


def test_config_creation():
    """Test that configuration can be created with default values."""
    config = Config()
    
    assert config.api_base_url == "https://sv2.xerocube.ir:2083/v1"
    assert config.api_key == "MY_SECRET_API_KEY"
    assert config.model_name == "gemini-flash"
    assert config.pdf_input_path == "./"
    assert config.image_output_dir == "./OCR_Processed_Images"
    assert config.output_file == "book.md"
    assert config.pdf_zoom_x == 2.0
    assert config.pdf_zoom_y == 2.0
    assert config.target_language == "en"


def test_config_with_custom_values():
    """Test that configuration can be created with custom values."""
    config = Config(
        api_base_url="https://test.example.com/v1",
        api_key="test_key",
        model_name="gpt-4",
        pdf_input_path="./test_pdfs",
        image_output_dir="./test_images",
        output_file="test_output.md",
        pdf_zoom_x=3.0,
        pdf_zoom_y=3.0,
        target_language="fa"
    )
    
    assert config.api_base_url == "https://test.example.com/v1"
    assert config.api_key == "test_key"
    assert config.model_name == "gpt-4"
    assert config.pdf_input_path == "./test_pdfs"
    assert config.image_output_dir == "./test_images"
    assert config.output_file == "test_output.md"
    assert config.pdf_zoom_x == 3.0
    assert config.pdf_zoom_y == 3.0
    assert config.target_language == "fa"


def test_config_pdf_matrix():
    """Test that PDF matrix is created correctly."""
    config = Config(pdf_zoom_x=2.0, pdf_zoom_y=3.0)
    
    # The matrix property should create a fitz.Matrix object
    # We can't easily test the matrix itself without importing fitz here
    # So we just ensure the property exists and can be accessed
    matrix = config.pdf_matrix
    assert matrix is not None


if __name__ == "__main__":
    test_config_creation()
    test_config_with_custom_values()
    test_config_pdf_matrix()
    print("All tests passed!")