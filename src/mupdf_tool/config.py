"""
Configuration management for MuPDF Tool.
"""
import os
from dataclasses import dataclass
from typing import Optional

# Try to load environment variables from .env file if available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # dotenv is optional, so we don't require it
    pass


@dataclass
class Config:
    """Configuration class holding all settings for the application."""

    # API settings
    api_base_url: str = os.getenv("API_BASE_URL")
    api_key: str = os.getenv("API_KEY", "MY_SECRET_API_KEY")
    model_name: str = os.getenv("MODEL_NAME", "gemini-flash")

    # PDF processing settings
    pdf_input_path: str = os.getenv("PDF_INPUT_PATH", "./")
    image_output_dir: str = os.getenv("IMAGE_OUTPUT_DIR", "./OCR_Processed_Images")
    output_file: str = os.getenv("OUTPUT_FILE", "book.md")

    # Image conversion settings
    pdf_zoom_x: float = float(os.getenv("PDF_ZOOM_X", "2.0"))
    pdf_zoom_y: float = float(os.getenv("PDF_ZOOM_Y", "2.0"))

    # Language settings
    target_language: str = os.getenv("TARGET_LANGUAGE", "en")  # "en" or "fa"

    @property
    def pdf_matrix(self):
        """
        Get the PDF matrix for image conversion.

        Returns:
            fitz.Matrix: The matrix for PDF to image conversion
        """
        import pymupdf as fitz  # PyMuPDF
        return fitz.Matrix(self.pdf_zoom_x, self.pdf_zoom_y)
