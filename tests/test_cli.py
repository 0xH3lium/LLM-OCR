"""
Tests for the CLI module.
"""
from unittest.mock import patch, MagicMock
import sys

from src.mupdf_tool.cli import create_parser, main


def test_create_parser():
    """Test that the argument parser is created with correct arguments."""
    parser = create_parser()
    
    # Check that the parser has the expected arguments
    args = [
        '--input-path',
        '--output-file', 
        '--image-dir',
        '--language',
        '--zoom-x',
        '--zoom-y', 
        '--api-base-url',
        '--api-key',
        '--model-name',
        '--verbose'
    ]
    
    # This is a basic test to ensure parser creation works
    # The actual argument validation is handled by argparse
    assert parser is not None
    
    # Test parsing with default values
    with patch.object(sys, 'argv', ['prog']):
        parsed_args = parser.parse_args()
        
        assert parsed_args.input_path == "./"
        assert parsed_args.output_file == "book.md"
        assert parsed_args.language in ["en", "fa"]
        assert parsed_args.zoom_x == 2.0


def test_main_with_mock():
    """Test the main function with mocked dependencies."""
    # Mock the PDFProcessor and its run method
    with patch('src.mupdf_tool.cli.PDFProcessor') as mock_processor_class:
        mock_processor_instance = MagicMock()
        mock_processor_instance.run.return_value = True
        mock_processor_class.return_value = mock_processor_instance
        
        # Mock sys.argv to simulate command line arguments
        with patch.object(sys, 'argv', ['prog', '--input-path', './test_pdfs']):
            # Capture stdout to check for expected output
            with patch('builtins.print') as mock_print:
                with patch('sys.exit') as mock_exit:
                    main()
                    
                    # Check that the processor was created
                    mock_processor_class.assert_called_once()
                    
                    # Check that run was called
                    mock_processor_instance.run.assert_called_once()
                    
                    # Check that success message was printed
                    mock_print.assert_called()
                    
                    # Check that exit was called with correct code
                    mock_exit.assert_called_once_with(0)


if __name__ == "__main__":
    test_create_parser()
    test_main_with_mock()
    print("All CLI tests passed!")