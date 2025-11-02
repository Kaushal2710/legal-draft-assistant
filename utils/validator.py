"""
Validator Module
Validates user input for different field types.
"""

import re
from datetime import datetime
from typing import Tuple, Optional


class Validator:
    """Validate user input for legal document fields."""
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, Optional[str]]:
        """
        Validate email address.
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not email or not email.strip():
            return False, "Email is required"
        
        email = email.strip()
        
        # Basic email regex
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(pattern, email):
            return False, "Invalid email format"
        
        return True, None
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, Optional[str]]:
        """
        Validate phone number.
        
        Args:
            phone: Phone number to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not phone or not phone.strip():
            return False, "Phone number is required"
        
        phone = phone.strip()
        
        # Remove common formatting characters
        cleaned = re.sub(r'[\s\-\(\)\.]', '', phone)
        
        # Check if it's all digits and reasonable length
        if not cleaned.replace('+', '').isdigit():
            return False, "Phone number should contain only digits"
        
        if len(cleaned) < 10 or len(cleaned) > 15:
            return False, "Phone number should be between 10-15 digits"
        
        return True, None
    
    @staticmethod
    def validate_date(date_str: str, formats: list = None) -> Tuple[bool, Optional[str]]:
        """
        Validate date string.
        
        Args:
            date_str: Date string to validate
            formats: List of acceptable date formats
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not date_str or not date_str.strip():
            return False, "Date is required"
        
        if formats is None:
            formats = [
                '%Y-%m-%d',      # 2024-01-15
                '%m/%d/%Y',      # 01/15/2024
                '%d/%m/%Y',      # 15/01/2024
                '%B %d, %Y',     # January 15, 2024
                '%b %d, %Y',     # Jan 15, 2024
                '%d %B %Y',      # 15 January 2024
                '%d %b %Y',      # 15 Jan 2024
            ]
        
        date_str = date_str.strip()
        
        for fmt in formats:
            try:
                datetime.strptime(date_str, fmt)
                return True, None
            except ValueError:
                continue
        
        return False, "Invalid date format. Try: MM/DD/YYYY or Month DD, YYYY"
    
    @staticmethod
    def validate_number(number_str: str, allow_decimal: bool = True) -> Tuple[bool, Optional[str]]:
        """
        Validate numeric input.
        
        Args:
            number_str: Number string to validate
            allow_decimal: Whether to allow decimal values
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not number_str or not number_str.strip():
            return False, "Number is required"
        
        number_str = number_str.strip().replace(',', '')
        
        try:
            if allow_decimal:
                float(number_str)
            else:
                int(number_str)
            return True, None
        except ValueError:
            return False, "Invalid number format"
    
    @staticmethod
    def validate_text(text: str, min_length: int = 1, max_length: int = 1000) -> Tuple[bool, Optional[str]]:
        """
        Validate text input.
        
        Args:
            text: Text to validate
            min_length: Minimum length
            max_length: Maximum length
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not text or not text.strip():
            return False, "This field is required"
        
        text = text.strip()
        
        if len(text) < min_length:
            return False, f"Minimum length is {min_length} characters"
        
        if len(text) > max_length:
            return False, f"Maximum length is {max_length} characters"
        
        return True, None
    
    @staticmethod
    def validate_name(name: str) -> Tuple[bool, Optional[str]]:
        """
        Validate person or company name.
        
        Args:
            name: Name to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not name or not name.strip():
            return False, "Name is required"
        
        name = name.strip()
        
        if len(name) < 2:
            return False, "Name is too short"
        
        if len(name) > 200:
            return False, "Name is too long"
        
        # Check for reasonable characters (letters, spaces, hyphens, apostrophes, periods)
        if not re.match(r"^[a-zA-Z\s\-'\.]+$", name):
            return False, "Name contains invalid characters"
        
        return True, None
    
    @staticmethod
    def validate_address(address: str) -> Tuple[bool, Optional[str]]:
        """
        Validate address.
        
        Args:
            address: Address to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not address or not address.strip():
            return False, "Address is required"
        
        address = address.strip()
        
        if len(address) < 10:
            return False, "Address seems too short"
        
        if len(address) > 500:
            return False, "Address is too long"
        
        return True, None
    
    @staticmethod
    def validate_by_type(value: str, field_type: str) -> Tuple[bool, Optional[str]]:
        """
        Validate value based on field type.
        
        Args:
            value: Value to validate
            field_type: Type of field (email, phone, date, number, text, name, address)
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        validators = {
            'email': Validator.validate_email,
            'phone': Validator.validate_phone,
            'date': Validator.validate_date,
            'number': Validator.validate_number,
            'name': Validator.validate_name,
            'address': Validator.validate_address,
            'text': Validator.validate_text,
        }
        
        validator = validators.get(field_type, Validator.validate_text)
        return validator(value)
    
    @staticmethod
    def sanitize_input(value: str) -> str:
        """
        Sanitize user input.
        
        Args:
            value: Input value
            
        Returns:
            Sanitized value
        """
        if not value:
            return ""
        
        # Strip whitespace
        value = value.strip()
        
        # Remove control characters
        value = ''.join(char for char in value if ord(char) >= 32 or char == '\n')
        
        return value
