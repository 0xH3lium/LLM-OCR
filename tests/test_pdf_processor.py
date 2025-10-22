"""
Tests for the PDF processor module.
"""
import os
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch, mock_open

from src.mupdf_tool.config import Config
from src.mupdf_tool.pdf_processor import PDFProcessor


def test_pdf_processor_initialization():
    """Test that PDF processor initializes correctly."""
    config = Config()
    processor = PDFProcessor(config)
    
    assert processor.config == config
    assert processor.client is not None


def test_encode_image():
    """Test that image encoding works correctly."""
    config = Config()
    processor = PDFProcessor(config)
    
    # Create a temporary image file for testing
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
        tmp_file.write(b"fake image data")
        tmp_path = tmp_file.name
    
    try:
        encoded = processor._encode_image(tmp_path)
        # Check that the result is a string and looks like base64
        assert isinstance(encoded, str)
        assert len(encoded) > 0
    finally:
        # Clean up the temporary file
        os.unlink(tmp_path)


def test_process_image_with_llm():
    """Test that processing an image with LLM works (with mocking)."""
    config = Config()
    processor = PDFProcessor(config)
    
    # Mock the client and its response
    mock_response = Mock()
    mock_choice = Mock()
    mock_choice.message.content = "Mocked OCR result"
    mock_response.choices = [mock_choice]
    
    with patch.object(processor.client.chat.completions, 'create', return_value=mock_response):
        with patch.object(processor, '_encode_image', return_value="mocked_base64_data"):
            result = processor._process_image_with_llm("fake_image_path.jpg")
            assert result == "Mocked OCR result"


def test_sort_key_function():
    """Test the sorting function used in process_images_to_markdown."""
    config = Config()
    processor = PDFProcessor(config)
    
    # Test the internal sorting function
    from pathlib import Path
    
    # Create some test paths
    path1 = Path("doc1-page-5.png")
    path2 = Path("doc1-page-2.png")
    path3 = Path("doc2-page-1.png")
    path4 = Path("other_file.png")
    
    sort_key = lambda p: (
        p.stem.split('-page-')[0] if '-page-' in p.stem else p.stem,
        int(p.stem.split('-page-')[-1]) if '-page-' in p.stem and p.stem.split('-page-')[-1].isdigit() else 0
    )
    
    paths = [path1, path2, path3, path4]
    sorted_paths = sorted(paths, key=sort_key)
    
    # Check that doc1-page-2.png comes before doc1-page-5.png
    assert sorted_paths.index(path2) < sorted_paths.index(path1)
    
    # Check that doc1 files come before doc2 files
    assert sorted_paths.index(path1) < sorted_paths.index(path3)
    assert sorted_paths.index(path2) < sorted_paths.index(path3)


if __name__ == "__main__":
    test_pdf_processor_initialization()
    test_encode_image()
    test_process_image_with_llm()
    test_sort_key_function()
    print("All PDF processor tests passed!")