"""
Document Parser Module
Extracts placeholders from .docx files and returns structured data.
"""

import re
from typing import List, Dict, Tuple
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table


class DocParser:
    """Parse legal document templates and extract placeholders."""
    
    # Regex patterns for different placeholder formats
    PATTERNS = {
        'angle_brackets': r'<<\s*([^<>]+?)\s*>>',       # <<ClientName>>
        'curly_braces': r'\{\{\s*([^\{\}]+?)\s*\}\}',   # {{EffectiveDate}}
        'square_brackets': r'\[([A-Z_][^\]]*)\]',       # [LAW_STATE]
        'underscores': r'_{3,}',                         # _____
    }
    
    def __init__(self, docx_path: str):
        """Initialize parser with document path."""
        self.doc = Document(docx_path)
        self.placeholders = []
        self.placeholder_counter = 0
        
    def extract_placeholders(self) -> List[Dict]:
        """
        Extract all placeholders from the document.
        
        Returns:
            List of placeholder dictionaries with id, raw_text, label, location, type
        """
        self.placeholders = []
        self.placeholder_counter = 0
        
        # Parse paragraphs
        for para_idx, paragraph in enumerate(self.doc.paragraphs):
            self._extract_from_paragraph(paragraph, f"paragraph_{para_idx}")
        
        # Parse tables
        for table_idx, table in enumerate(self.doc.tables):
            self._extract_from_table(table, f"table_{table_idx}")
        
        # Remove duplicates while preserving order
        seen = set()
        unique_placeholders = []
        for ph in self.placeholders:
            if ph['raw_text'] not in seen:
                seen.add(ph['raw_text'])
                unique_placeholders.append(ph)
        
        # Filter out irrelevant placeholders
        filtered_placeholders = [ph for ph in unique_placeholders if self._should_include_placeholder(ph)]
        
        return filtered_placeholders
    
    def _should_include_placeholder(self, placeholder: Dict) -> bool:
        """
        Determine if a placeholder should be included for filling.
        
        Args:
            placeholder: Placeholder dictionary
            
        Returns:
            True if placeholder should be asked, False if it should be skipped
        """
        label = placeholder.get('original_label', '').strip().lower()
        clean_label = placeholder.get('label', '').strip().lower()
        
        # Skip empty or meaningless labels
        if not label or label in ['', ' ', 'field', 'text', 'value']:
            return False
        
        # Skip generic or placeholder labels that indicate they shouldn't be filled
        skip_patterns = [
            'example', 'sample', 'test', 'dummy', 'placeholder',
            'fill here', 'enter here', 'type here', 'insert here',
            'your name', 'your address', 'your email', 'your phone',
            'n/a', 'none', 'null', 'empty'
        ]
        
        if any(pattern in label for pattern in skip_patterns):
            return False
        
        # Skip if label is just numbers or special characters
        if re.match(r'^[\d\s\W]+$', label):
            return False
        
        # Skip very short labels (less than 2 characters)
        if len(label) < 2:
            return False
        
        # Skip underscores-only placeholders with generic labels
        if placeholder.get('type') == 'underscores' and clean_label.startswith('Field '):
            return False
        
        return True
    
    def _extract_from_paragraph(self, paragraph: Paragraph, location: str):
        """Extract placeholders from a paragraph."""
        text = paragraph.text
        
        # Check each pattern type
        for pattern_type, pattern in self.PATTERNS.items():
            matches = re.finditer(pattern, text)
            
            for match in matches:
                if pattern_type == 'underscores':
                    # For underscores, create a generic label
                    raw_text = match.group(0)
                    label = f"Field_{self.placeholder_counter + 1}"
                else:
                    raw_text = match.group(0)
                    label = match.group(1).strip()
                
                # Clean label: remove special chars, convert to title case
                clean_label = self._clean_label(label)
                
                placeholder = {
                    'id': f"ph_{self.placeholder_counter}",
                    'raw_text': raw_text,
                    'label': clean_label,
                    'original_label': label,
                    'location': location,
                    'type': pattern_type,
                    'position': match.start()
                }
                
                self.placeholders.append(placeholder)
                self.placeholder_counter += 1
    
    def _extract_from_table(self, table: Table, location: str):
        """Extract placeholders from table cells."""
        for row_idx, row in enumerate(table.rows):
            for cell_idx, cell in enumerate(row.cells):
                cell_location = f"{location}_row{row_idx}_cell{cell_idx}"
                for para in cell.paragraphs:
                    self._extract_from_paragraph(para, cell_location)
    
    def _clean_label(self, label: str) -> str:
        """
        Clean and format placeholder label for display.
        
        Args:
            label: Raw label extracted from placeholder
            
        Returns:
            Cleaned, human-readable label
        """
        # Remove special characters
        label = re.sub(r'[_\-\.]+', ' ', label)
        
        # Convert camelCase or PascalCase to spaces
        label = re.sub(r'([a-z])([A-Z])', r'\1 \2', label)
        
        # Capitalize words
        label = label.title()
        
        # Clean up whitespace
        label = ' '.join(label.split())
        
        return label
    
    def get_document_preview(self, max_chars: int = 500) -> str:
        """
        Get a preview of the document content.
        
        Args:
            max_chars: Maximum characters to return
            
        Returns:
            Document preview text
        """
        text = '\n'.join([para.text for para in self.doc.paragraphs if para.text.strip()])
        
        if len(text) > max_chars:
            return text[:max_chars] + "..."
        
        return text
    
    def get_placeholder_summary(self) -> Dict:
        """
        Get summary statistics about placeholders.
        
        Returns:
            Dictionary with placeholder counts by type
        """
        summary = {
            'total': len(self.placeholders),
            'by_type': {}
        }
        
        for ph in self.placeholders:
            ph_type = ph['type']
            summary['by_type'][ph_type] = summary['by_type'].get(ph_type, 0) + 1
        
        return summary
    
    def guess_placeholder_type(self, label: str) -> str:
        """
        Guess the expected input type based on placeholder label.
        
        Args:
            label: Placeholder label
            
        Returns:
            Suggested type: 'date', 'email', 'phone', 'number', 'text'
        """
        label_lower = label.lower()
        
        # Date indicators
        if any(word in label_lower for word in ['date', 'day', 'month', 'year', 'time']):
            return 'date'
        
        # Email indicators
        if any(word in label_lower for word in ['email', 'e-mail', 'mail']):
            return 'email'
        
        # Phone indicators
        if any(word in label_lower for word in ['phone', 'mobile', 'telephone', 'contact']):
            return 'phone'
        
        # Number indicators
        if any(word in label_lower for word in ['amount', 'price', 'number', 'quantity', 'count']):
            return 'number'
        
        # Default to text
        return 'text'
