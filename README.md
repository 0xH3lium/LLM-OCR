# MuPDF Tool

A comprehensive PDF processing tool that converts PDF files to structured markdown using OCR capabilities.

## Features

- Convert PDF files to high-quality images for OCR processing
- Extract text content using AI-powered OCR
- Generate structured markdown with LaTeX equations
- Support for both English and Persian languages
- Configurable output formatting
- Command-line interface for easy usage

## Installation

```bash
pip install -e .
```

Or install the dependencies directly:

```bash
pip install PyMuPDF openai
```

## Usage

### Command Line Interface

Basic usage:
```bash
python main.py
```

With custom parameters:
```bash
python main.py --input-path ./my_pdfs --output-file my_book.md --language fa --verbose
```

### Available Options

- `--input-path`: Path to look for PDF files (default: ./)
- `--output-file`: Output markdown file (default: book.md)
- `--image-dir`: Directory for converted images (default: ./OCR_Processed_Images)
- `--language`: Target language for output (en or fa, default: en)
- `--zoom-x`: Horizontal zoom factor for PDF conversion (default: 2.0)
- `--zoom-y`: Vertical zoom factor for PDF conversion (default: 2.0)
- `--api-base-url`: API base URL (default: https://sv2.xerocube.ir:2083/v1)
- `--api-key`: API key for the service
- `--model-name`: Model name to use for OCR (default: gemini-flash)
- `--verbose`: Enable verbose logging

### Environment Variables

You can also configure the tool using environment variables:

- `API_BASE_URL`: API base URL
- `API_KEY`: API key
- `MODEL_NAME`: Model name to use
- `PDF_INPUT_PATH`: Input path for PDF files
- `IMAGE_OUTPUT_DIR`: Directory for converted images
- `OUTPUT_FILE`: Output markdown file
- `PDF_ZOOM_X`: Horizontal zoom factor
- `PDF_ZOOM_Y`: Vertical zoom factor
- `TARGET_LANGUAGE`: Target language ("en" or "fa")

For convenience, you can create a `.env` file in the project root with your configuration:

```bash
# .env
API_KEY=your_actual_api_key_here
PDF_INPUT_PATH=./my_pdfs
OUTPUT_FILE=my_output.md
TARGET_LANGUAGE=en
```

## Project Structure

```
mupdf/
├── src/
│   └── mupdf_tool/
│       ├── __init__.py
│       ├── config.py          # Configuration management
│       ├── logging_utils.py   # Logging utilities
│       ├── pdf_processor.py   # Core PDF processing logic
│       ├── prompts.py         # Language-specific prompts
│       └── cli.py            # Command line interface
├── tests/                    # Test files
├── config/                   # Configuration files
├── main.py                   # Main entry point
├── pyproject.toml           # Project metadata and dependencies
└── README.md               # This file
```

## Configuration

The tool can be configured through command-line arguments, environment variables, or by modifying the configuration directly in code.

## Development

To run tests:
```bash
python -m pytest tests/
```

To run with development settings:
```bash
python main.py --verbose
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.