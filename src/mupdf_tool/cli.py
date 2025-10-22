"""
Command Line Interface for MuPDF Tool.
"""
import argparse
import sys
from pathlib import Path

from .config import Config
from .pdf_processor import PDFProcessor


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Convert PDF files to structured markdown using OCR",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        "--input-path",
        type=str,
        default=None,
        help="Path to look for PDF files (default: from PDF_INPUT_PATH env var or ./)"
    )

    parser.add_argument(
        "--output-file",
        type=str,
        default=None,
        help="Output markdown file (default: from OUTPUT_FILE env var or book.md)"
    )

    parser.add_argument(
        "--image-dir",
        type=str,
        default=None,
        help="Directory for converted images (default: from IMAGE_OUTPUT_DIR env var or ./OCR_Processed_Images)"
    )

    parser.add_argument(
        "--language",
        type=str,
        choices=["en", "fa"],
        default=None,
        help="Target language for output (default: from TARGET_LANGUAGE env var or en)"
    )

    parser.add_argument(
        "--zoom-x",
        type=float,
        default=None,
        help="Horizontal zoom factor for PDF conversion (default: from PDF_ZOOM_X env var or 2.0)"
    )

    parser.add_argument(
        "--zoom-y",
        type=float,
        default=None,
        help="Vertical zoom factor for PDF conversion (default: from PDF_ZOOM_Y env var or 2.0)"
    )

    parser.add_argument(
        "--api-base-url",
        type=str,
        default=None,
        help="API base URL (default: from API_BASE_URL env var or https://sv2.xerocube.ir:2083/v1)"
    )

    parser.add_argument(
        "--api-key",
        type=str,
        default=None,
        help="API key for the service (default: from API_KEY env var)"
    )

    parser.add_argument(
        "--model-name",
        type=str,
        default=None,
        help="Model name to use for OCR (default: from MODEL_NAME env var or gemini-flash)"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )

    return parser


def main() -> None:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    # Create configuration from arguments, using env vars as defaults
    kwargs = {}
    if args.api_base_url is not None:
        kwargs['api_base_url'] = args.api_base_url
    if args.api_key is not None:
        kwargs['api_key'] = args.api_key
    if args.model_name is not None:
        kwargs['model_name'] = args.model_name
    if args.input_path is not None:
        kwargs['pdf_input_path'] = args.input_path
    if args.image_dir is not None:
        kwargs['image_output_dir'] = args.image_dir
    if args.output_file is not None:
        kwargs['output_file'] = args.output_file
    if args.zoom_x is not None:
        kwargs['pdf_zoom_x'] = args.zoom_x
    if args.zoom_y is not None:
        kwargs['pdf_zoom_y'] = args.zoom_y
    if args.language is not None:
        kwargs['target_language'] = args.language
    config = Config(**kwargs)

    # Create and run the PDF processor
    processor = PDFProcessor(config)

    # Set logging level based on verbose flag
    if args.verbose:
        import logging
        processor.logger.setLevel(logging.DEBUG)

    success = processor.run()

    if success:
        print(f"PDF processing completed successfully! Output saved to: {config.output_file}")
        sys.exit(0)
    else:
        print("PDF processing failed!")
        sys.exit(1)
