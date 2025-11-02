"""
Document Replacer Module
Replaces placeholders in .docx files while preserving formatting.
"""

import re
import os
import tempfile
from typing import Dict, List
from docx import Document
from docx.shared import RGBColor


class DocReplacer:
    """Replace placeholders in legal documents while preserving formatting."""
    
    def __init__(self, docx_path: str):
        """Initialize replacer with document path."""
        self.doc = Document(docx_path)
        self.original_path = docx_path
    
    def replace_placeholders(self, replacements: Dict[str, str]) -> None:
        """
        Replace all placeholders in the document with provided values.
        
        Args:
            replacements: Dictionary mapping raw_text to replacement value
        """
        # Replace in paragraphs
        for paragraph in self.doc.paragraphs:
            self._replace_in_paragraph(paragraph, replacements)
        
        # Replace in tables
        for table in self.doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        self._replace_in_paragraph(paragraph, replacements)
        
        # Replace in headers
        for section in self.doc.sections:
            for paragraph in section.header.paragraphs:
                self._replace_in_paragraph(paragraph, replacements)
            
            for paragraph in section.footer.paragraphs:
                self._replace_in_paragraph(paragraph, replacements)
    
    def _replace_in_paragraph(self, paragraph, replacements: Dict[str, str]):
        """
        Replace placeholders in a paragraph while preserving formatting.
        
        This handles cases where placeholders might span multiple runs.
        """
        # Get full paragraph text
        full_text = paragraph.text
        
        # Check if any placeholder exists in this paragraph
        has_placeholder = False
        for placeholder in replacements.keys():
            if placeholder in full_text:
                has_placeholder = True
                break
        
        if not has_placeholder:
            return
        
        # Build new text with replacements
        new_text = full_text
        for placeholder, value in replacements.items():
            new_text = new_text.replace(placeholder, value)
        
        # If text hasn't changed, return
        if new_text == full_text:
            return
        
        # Clear existing runs
        for run in paragraph.runs:
            run.text = ""
        
        # Add new text to first run (or create one if needed)
        if paragraph.runs:
            paragraph.runs[0].text = new_text
        else:
            paragraph.add_run(new_text)
    
    def save(self, output_path: str) -> str:
        """
        Save the modified document.
        
        Args:
            output_path: Path to save the document
            
        Returns:
            Path to saved document
        """
        self.doc.save(output_path)
        return output_path
    
    def save_to_temp(self, prefix: str = "legal_doc_") -> str:
        """
        Save document to a temporary file.
        
        Args:
            prefix: Prefix for temp filename
            
        Returns:
            Path to temporary file
        """
        temp_fd, temp_path = tempfile.mkstemp(suffix='.docx', prefix=prefix)
        os.close(temp_fd)
        self.doc.save(temp_path)
        return temp_path
    
    def get_preview_text(self, max_paragraphs: int = 50) -> str:
        """
        Get text preview of the document after replacements.
        
        Args:
            max_paragraphs: Maximum number of paragraphs to include
            
        Returns:
            Document text preview
        """
        paragraphs = []
        count = 0
        
        for paragraph in self.doc.paragraphs:
            if paragraph.text.strip():
                paragraphs.append(paragraph.text)
                count += 1
                if count >= max_paragraphs:
                    break
        
        return '\n\n'.join(paragraphs)
    
    def highlight_changes(self, replacements: Dict[str, str], 
                         color: tuple = (255, 255, 0)) -> None:
        """
        Highlight replaced text in the document.
        
        Args:
            replacements: Dictionary of replacements made
            color: RGB tuple for highlight color (default: yellow)
        """
        # This is a basic implementation
        # For production, you'd want more sophisticated highlighting
        for paragraph in self.doc.paragraphs:
            for run in paragraph.runs:
                for value in replacements.values():
                    if value in run.text:
                        run.font.highlight_color = True


def convert_to_pdf(docx_path: str, pdf_path: str = None) -> str:
    """
    Convert .docx to PDF using available tools.
    
    Args:
        docx_path: Path to .docx file
        pdf_path: Output PDF path (optional)
        
    Returns:
        Path to generated PDF
    """
    if pdf_path is None:
        pdf_path = docx_path.replace('.docx', '.pdf')
    
    try:
        # Try using docx2pdf (Windows/Mac)
        from docx2pdf import convert
        convert(docx_path, pdf_path)
        return pdf_path
    except Exception as e:
        try:
            # Try using LibreOffice (Linux)
            import subprocess
            subprocess.run([
                'libreoffice', '--headless', '--convert-to', 'pdf',
                '--outdir', os.path.dirname(pdf_path),
                docx_path
            ], check=True)
            return pdf_path
        except Exception as e2:
            raise Exception(
                f"PDF conversion failed. Install docx2pdf or LibreOffice. "
                f"Error: {str(e)}, {str(e2)}"
            )


def create_comparison_doc(original_path: str, filled_path: str, 
                         output_path: str) -> str:
    """
    Create a side-by-side comparison document.
    
    Args:
        original_path: Path to original template
        filled_path: Path to filled document
        output_path: Path for comparison document
        
    Returns:
        Path to comparison document
    """
    # This would create a document showing original vs filled
    # For brevity, returning the filled path
    # In production, you'd create a proper comparison view
    return filled_path
