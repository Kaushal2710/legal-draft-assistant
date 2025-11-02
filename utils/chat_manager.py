"""
Chat Manager Module
Handles conversational interface for filling placeholders using Gemini AI.
"""

import os
from typing import List, Dict, Optional
import google.generativeai as genai


class ChatManager:
    """Manage conversational placeholder filling with Gemini AI."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize chat manager.
        
        Args:
            api_key: Gemini API key (optional, can use env variable)
        """
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        self.model = None
        self.chat = None
        
        if self.api_key and self.api_key.strip():
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                self.chat = self.model.start_chat(history=[])
            except Exception as e:
                print(f"Failed to initialize Gemini: {e}")
                self.model = None
    
    def is_available(self) -> bool:
        """Check if AI assistant is available."""
        return self.model is not None
    
    def generate_welcome_message(self, placeholders: List[Dict]) -> str:
        """
        Generate a welcome message introducing the document.
        
        Args:
            placeholders: List of detected placeholders
            
        Returns:
            Welcome message
        """
        count = len(placeholders)
        
        if self.is_available():
            try:
                prompt = f"""You are a helpful legal document assistant. 
A user has uploaded a legal document template with {count} placeholders that need to be filled.
Generate a brief, friendly welcome message (2-3 sentences) explaining that you'll help them fill out the document.
Be professional but warm."""
                
                response = self.chat.send_message(prompt)
                return response.text
            except Exception as e:
                pass
        
        # Fallback message
        return (
            f"👋 Welcome! I've detected **{count} placeholder(s)** in your document. "
            f"I'll help you fill them out one by one. Let's get started!"
        )
    
    def generate_field_question(self, placeholder: Dict, context: str = "", all_placeholders: List[Dict] = None) -> str:
        """
        Generate a natural, context-aware question for a placeholder field.
        
        Args:
            placeholder: Placeholder dictionary
            context: Optional context about the document
            all_placeholders: List of all placeholders for better context
            
        Returns:
            Question text
        """
        label = placeholder['label']
        ph_type = placeholder.get('type', 'text')
        
        if self.is_available():
            try:
                # Build context from all placeholders
                if all_placeholders:
                    context_info = "Document contains these fields: " + ", ".join([p['label'] for p in all_placeholders[:5]])
                    if len(all_placeholders) > 5:
                        context_info += f" and {len(all_placeholders) - 5} more"
                else:
                    context_info = "Legal document template"
                
                prompt = f"""You are a legal document assistant helping fill out a contract or agreement.
Generate a natural, professional question for this specific field:

Field: {label}
Field Type: {ph_type}
Document Context: {context_info}

Create a question that:
- Is specific and relevant to legal documents
- Uses appropriate legal terminology
- Is conversational but professional
- Helps the user understand what information is needed
- Is one clear sentence

Examples:
- "What is the full legal name of the party signing this agreement?"
- "What is the effective date when this contract becomes active?"
- "Please provide the complete mailing address for service of process."

Question:"""
                
                response = self.chat.send_message(prompt)
                question = response.text.strip().strip('"\'')
                
                # Clean up the response
                if question.startswith("Question:"):
                    question = question.replace("Question:", "").strip()
                if question.startswith('"') and question.endswith('"'):
                    question = question[1:-1]
                    
                return question
            except Exception as e:
                print(f"AI question generation failed: {e}")
        
        # Enhanced fallback questions with legal context
        return self._generate_enhanced_fallback_question(label, ph_type)
    
    def _generate_enhanced_fallback_question(self, label: str, ph_type: str) -> str:
        """Generate an enhanced fallback question with legal context."""
        # Legal field mappings with context-aware questions
        legal_questions = {
            # Party information
            'client name': "What is the client's full legal name as it should appear in the agreement?",
            'clientname': "What is the client's full legal name as it should appear in the agreement?",
            'party name': "What is the full legal name of the party to this agreement?",
            'company name': "What is the full legal name of the company or entity?",
            'business name': "What is the registered business name or DBA?",
            
            # Contact information
            'address': "What is the complete mailing address for legal notices and correspondence?",
            'email': "What is the email address for official communications?",
            'phone': "What is the telephone number for contact purposes?",
            
            # Dates
            'date': f"What is the {label.lower()} for this agreement?",
            'effective date': "What is the date when this agreement becomes effective?",
            'execution date': "What is the date of execution/signing?",
            'termination date': "What is the termination or expiration date?",
            
            # Financial
            'amount': f"What is the {label.lower()} amount in dollars?",
            'fee': "What is the fee amount to be charged?",
            'compensation': "What is the compensation amount or rate?",
            
            # Legal specifics
            'state': "Which state/province has jurisdiction over this agreement?",
            'jurisdiction': "Which jurisdiction governs this agreement?",
            'governing law': "Which state's/province's laws will govern this agreement?",
            
            # Services/Projects
            'services': "Please describe the services to be provided under this agreement.",
            'description': "Please provide a detailed description of the subject matter.",
            'scope': "What is the scope of work or services to be performed?",
        }
        
        # Check for partial matches in field labels
        label_lower = label.lower()
        for key, question in legal_questions.items():
            if key in label_lower or label_lower in key:
                return question
        
        # Type-based fallbacks
        type_questions = {
            'date': f"📅 What is the {label}?",
            'email': f"📧 What is the {label}?",
            'phone': f"📱 What is the {label}?",
            'number': f"🔢 What is the {label}?",
            'text': f"✏️ Please provide: {label}"
        }
        
        return type_questions.get(ph_type, f"Please provide: {label}")
    
    def validate_response(self, placeholder: Dict, user_input: str) -> tuple[bool, str]:
        """
        Validate user's response for a placeholder.
        
        Args:
            placeholder: Placeholder dictionary
            user_input: User's input
            
        Returns:
            Tuple of (is_valid, message)
        """
        if not user_input or not user_input.strip():
            return False, "❌ Please provide a value."
        
        label = placeholder['label']
        
        if self.is_available():
            try:
                prompt = f"""Validate this input for a legal document field:
- Field: {label}
- Input: {user_input}

Respond with only:
- "VALID" if the input seems appropriate
- "INVALID: [reason]" if there's a clear problem

Be lenient - only reject if there's an obvious issue."""
                
                response = self.chat.send_message(prompt)
                result = response.text.strip()
                
                if result.startswith("INVALID"):
                    reason = result.replace("INVALID:", "").strip()
                    return False, f"❌ {reason}"
                
                return True, "✅ Got it!"
            except Exception as e:
                pass
        
        # Basic validation
        return self._basic_validation(placeholder, user_input)
    
    def _basic_validation(self, placeholder: Dict, user_input: str) -> tuple[bool, str]:
        """Perform basic validation without AI."""
        import re
        
        # Email validation
        if 'email' in placeholder['label'].lower():
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', user_input):
                return False, "❌ Please provide a valid email address."
        
        # Date validation (basic)
        if 'date' in placeholder['label'].lower():
            if len(user_input) < 6:
                return False, "❌ Please provide a complete date."
        
        return True, "✅ Got it!"
    
    def generate_summary(self, filled_values: Dict[str, str]) -> str:
        """
        Generate a summary of filled values.
        
        Args:
            filled_values: Dictionary of filled placeholder values
            
        Returns:
            Summary text
        """
        if self.is_available():
            try:
                fields_text = "\n".join([f"- {k}: {v}" for k, v in filled_values.items()])
                
                prompt = f"""Briefly summarize these filled legal document fields in 1-2 sentences:
{fields_text}

Be professional and concise."""
                
                response = self.chat.send_message(prompt)
                return response.text
            except Exception as e:
                pass
        
        # Fallback summary
        count = len(filled_values)
        return f"✅ Successfully filled {count} field(s) in your document."
    
    def handle_user_message(self, message: str, context: Dict) -> str:
        """
        Handle general user messages in the chat.
        
        Args:
            message: User's message
            context: Current context (placeholders, filled_values, etc.)
            
        Returns:
            Assistant's response
        """
        if self.is_available():
            try:
                prompt = f"""You are a legal document assistant. 
The user said: "{message}"

Context: We're filling out a legal document template.
Respond helpfully and professionally in 1-2 sentences."""
                
                response = self.chat.send_message(prompt)
                return response.text
            except Exception as e:
                pass
        
        return "I'm here to help you fill out the document. Please answer the questions above."
    
    def suggest_value(self, placeholder: Dict, context: Dict) -> Optional[str]:
        """
        Suggest a value for a placeholder based on context.
        
        Args:
            placeholder: Placeholder dictionary
            context: Context including previously filled values
            
        Returns:
            Suggested value or None
        """
        if not self.is_available():
            return None
        
        try:
            filled = context.get('filled_values', {})
            if not filled:
                return None
            
            prompt = f"""Based on these already-filled fields:
{filled}

Suggest a reasonable value for: {placeholder['label']}
Respond with ONLY the suggested value, nothing else.
If you can't make a good suggestion, respond with "NONE"."""
            
            response = self.chat.send_message(prompt)
            suggestion = response.text.strip()
            
            if suggestion == "NONE" or len(suggestion) > 100:
                return None
            
            return suggestion
        except Exception:
            return None
