"""
Core PDF processing functionality for MuPDF Tool.
"""
import base64
import os
import shutil
from pathlib import Path
from typing import List, Optional
import pymupdf as fitz  # PyMuPDF
from openai import OpenAI

from .config import Config
from .logging_utils import setup_logger
from .prompts import get_prompt


class PDFProcessor:
    """Main class for handling PDF to markdown conversion using OCR."""

    def __init__(self, config: Config):
        """
        Initialize the PDF processor with the given configuration.

        Args:
            config: Configuration object containing all settings
        """
        self.config = config
        self.logger = setup_logger(self.__class__.__name__)

        # Initialize OpenAI client
        self.client = OpenAI(
            base_url=self.config.api_base_url,
            api_key=self.config.api_key
        )
        print(f"Using API Base URL: {self.config.api_base_url}"
        )
        print(f"Using API Key: {self.config.api_key[:4]}****")
        # Ensure output directory exists
        Path(self.config.image_output_dir).mkdir(parents=True, exist_ok=True)

    def convert_pdfs_to_images(self) -> bool:
        """
        Convert all PDF files in the input path to images.

        Returns:
            True if conversion was successful, False otherwise
        """
        self.logger.info(f"Starting PDF to image conversion...")
        self.logger.info(f"Looking for PDFs in: '{self.config.pdf_input_path}'")
        self.logger.info(f"Saving images to: '{self.config.image_output_dir}'")

        # Clean image directory before new conversion
        if os.path.exists(self.config.image_output_dir):
            self.logger.info(f"Clearing existing image directory: '{self.config.image_output_dir}'")
            shutil.rmtree(self.config.image_output_dir)

        Path(self.config.image_output_dir).mkdir(parents=True, exist_ok=True)

        # Find all PDF files
        pdf_files = list(Path(self.config.pdf_input_path).glob("*.pdf"))

        if not pdf_files:
            self.logger.warning("No PDF files found in the specified input path.")
            return False

        success_count = 0
        for pdf_path in pdf_files:
            if self._convert_single_pdf_to_images(pdf_path):
                success_count += 1

        self.logger.info(f"PDF to image conversion complete. {success_count}/{len(pdf_files)} PDFs processed.")
        return success_count > 0

    def _convert_single_pdf_to_images(self, pdf_path: Path) -> bool:
        """
        Convert a single PDF file to images.

        Args:
            pdf_path: Path to the PDF file

        Returns:
            True if conversion was successful, False otherwise
        """
        self.logger.info(f"Converting PDF: '{pdf_path.name}'")

        try:
            doc = fitz.open(pdf_path)
            pdf_base_name = pdf_path.stem

            for page_num in range(len(doc)):
                page = doc[page_num]
                pix = page.get_pixmap(matrix=self.config.pdf_matrix)

                # Generate unique filename
                image_name = f"{pdf_base_name}-page-{page_num}.png"
                image_path = Path(self.config.image_output_dir) / image_name
                pix.save(str(image_path))

                self.logger.debug(f"Saved page {page_num} as '{image_name}'")

            doc.close()
            return True

        except Exception as e:
            self.logger.error(f"Error converting '{pdf_path.name}': {e}")
            return False

    def process_images_to_markdown(self) -> bool:
        """
        Process all images in the image directory using OCR and save to markdown.

        Returns:
            True if processing was successful, False otherwise
        """
        self.logger.info("Starting OCR processing...")
        self.logger.info(f"Reading images from: '{self.config.image_output_dir}'")
        self.logger.info(f"Writing markdown to: '{self.config.output_file}'")

        # Get all image files
        image_extensions = ['.png', '.jpg', '.jpeg', '.bmp']
        image_files = []
        for ext in image_extensions:
            image_files.extend(Path(self.config.image_output_dir).glob(f"*{ext}"))
            image_files.extend(Path(self.config.image_output_dir).glob(f"*{ext.upper()}"))

        if not image_files:
            self.logger.warning(f"No image files found in '{self.config.image_output_dir}' to process.")
            return False

        # Sort by PDF name then by page number
        def sort_key(path: Path):
            name_part = path.stem
            if '-page-' in name_part:
                pdf_name, page_part = name_part.split('-page-')
                try:
                    page_num = int(page_part)
                except ValueError:
                    page_num = 0
                return (pdf_name, page_num)
            return (name_part, 0)

        image_files.sort(key=sort_key)

        # Clear output file at the start
        if os.path.exists(self.config.output_file):
            os.remove(self.config.output_file)
            self.logger.info(f"Cleared existing output file: '{self.config.output_file}'")

        # Process each image
        for image_path in image_files:
            self._process_single_image(image_path)

        self.logger.info("OCR processing complete!")
        return True

    def _process_single_image(self, image_path: Path) -> None:
        """
        Process a single image using OCR and append to output file.

        Args:
            image_path: Path to the image file to process
        """
        # Extract PDF name and page number from filename
        name_part = image_path.stem
        if '-page-' in name_part:
            pdf_name, page_part = name_part.split('-page-')
            try:
                page_num = int(page_part)
                display_info = f"{pdf_name} - Page {page_num}"
            except ValueError:
                display_info = f"{name_part}"
        else:
            display_info = f"{name_part}"

        self.logger.info(f"Processing: {display_info}")

        try:
            content = self._process_image_with_llm(str(image_path))

            # Append content to the results file
            with open(self.config.output_file, 'a', encoding='utf-8') as file:
                file.write(f"\n**{display_info}:**\n")
                file.write(content)
                file.write("\n\n---\n\n")

        except Exception as e:
            self.logger.error(f"Error processing {image_path.name}: {e}")
            # Write error message to output file
            with open(self.config.output_file, 'a', encoding='utf-8') as file:
                file.write(f"\n**Error processing {display_info}:**\n")
                file.write(f"```text\n{e}\n```\n\n---\n\n")

    def _process_image_with_llm(self, image_path: str) -> str:
        """
        Process a single image with the LLM and return the content.

        Args:
            image_path: Path to the image file

        Returns:
            Content generated by the LLM
        """
        encoded_image = self._encode_image(image_path)
        prompt = get_prompt(self.config.target_language)

        response = self.client.chat.completions.create(
            model=self.config.model_name,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{encoded_image}",
                            }
                        },
                    ],
                }
            ]
        )

        return response.choices[0].message.content

    def _encode_image(self, image_path: str) -> str:
        """
        Encode an image file into a base64 string.

        Args:
            image_path: Path to the image file

        Returns:
            Base64 encoded string of the image
        """
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')

    def run(self) -> bool:
        """
        Run the complete PDF to markdown conversion process.

        Returns:
            True if the entire process was successful, False otherwise
        """
        self.logger.info("Starting PDF to markdown conversion process...")

        # Step 1: Convert PDFs to images
        conversion_success = self.convert_pdfs_to_images()
        if not conversion_success:
            self.logger.error("PDF conversion failed or no PDFs were found.")
            return False

        # Step 2: Process images to markdown
        processing_success = self.process_images_to_markdown()
        if not processing_success:
            self.logger.error("Image processing failed.")
            return False

        self.logger.info("PDF to markdown conversion complete!")
        self.logger.info(f"Results saved to {self.config.output_file}")
        self.logger.info(f"Generated images are in {self.config.image_output_dir}")

        return True
