"""
Legal Template Assistant - Streamlit Web Application
AI-powered conversational assistant for filling legal document templates.
"""

import streamlit as st
import tempfile
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
from utils.doc_parser import DocParser
from utils.replacer import DocReplacer
from utils.chat_manager import ChatManager
from utils.validator import Validator


# Page configuration
st.set_page_config(
    page_title="Legal Template Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Always use dark mode

# Custom CSS with dark mode only
def get_custom_css():
    return """
    <style>
        /* Dark Mode Theme */
        .stApp {
            background-color: #0e1117;
            color: #c9d1d9;
        }
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            color: #58a6ff;
            text-align: center;
            margin-bottom: 1rem;
        }
        .sub-header {
            font-size: 1.2rem;
            color: #8b949e;
            text-align: center;
            margin-bottom: 2rem;
        }
        .placeholder-badge {
            background-color: #161b22;
            border: 1px solid #30363d;
            padding: 0.5rem;
            border-radius: 5px;
            margin: 0.5rem 0;
            color: #c9d1d9;
        }
        .success-message {
            background-color: #0d1117;
            border: 1px solid #238636;
            color: #7ee787;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        .preview-box {
            background-color: #161b22;
            border: 1px solid #30363d;
            padding: 1.5rem;
            border-radius: 5px;
            max-height: 500px;
            overflow-y: auto;
            color: #c9d1d9;
            font-family: 'Courier New', monospace;
            font-size: 0.9rem;
            line-height: 1.6;
            white-space: pre-wrap;
        }
        .chat-container {
            background-color: #0d1117;
            padding: 1rem;
            border-radius: 10px;
        }
        /* Center all content */
        .stApp > div > div > div > div {
            max-width: 800px;
            margin: 0 auto;
        }
        /* Progress bar */
        .stProgress > div > div {
            background-color: #238636;
        }
        /* Buttons */
        .stButton > button {
            background-color: #238636;
            color: white;
            border: none;
        }
        .stButton > button:hover {
            background-color: #2ea043;
        }
        /* File uploader - smaller size */
        .stFileUploader {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 5px;
            max-width: 500px;
            margin: 0 auto;
        }
        .stFileUploader > div > div > div > div {
            padding: 1rem !important;
        }
        /* Text input */
        .stTextInput > div > div > input {
            background-color: #161b22;
            color: #c9d1d9;
            border: 1px solid #30363d;
        }
        /* Chat input - narrower width */
        .stChatInput {
            max-width: 600px;
            margin: 0 auto;
        }
        .stChatInput > div > div > input {
            background-color: #161b22 !important;
            color: #c9d1d9 !important;
            border: 1px solid #30363d !important;
            max-width: 600px;
        }
        /* Additional dark mode elements */
        .stMarkdown, .stText, .stCaption {
            color: #c9d1d9 !important;
        }
        .stHeader, .stSubheader {
            color: #c9d1d9 !important;
        }
        .stSelectbox, .stMultiselect {
            background-color: #161b22 !important;
            color: #c9d1d9 !important;
        }
        .stSelectbox > div > div, .stMultiselect > div > div {
            background-color: #161b22 !important;
            color: #c9d1d9 !important;
        }
        /* Expander */
        .stExpander {
            background-color: #161b22 !important;
            border: 1px solid #30363d !important;
        }
        .stExpander > div > div > div {
            color: #c9d1d9 !important;
        }
        /* Center columns and content */
        .stColumns > div {
            display: flex;
            justify-content: center;
        }
        /* Center chat messages */
        .stChatMessage {
            margin: 0 auto;
            max-width: 700px;
        }
    </style>
    """

st.markdown(get_custom_css(), unsafe_allow_html=True)


# Initialize session state
def init_session_state():
    """Initialize all session state variables."""
    if 'uploaded_file' not in st.session_state:
        st.session_state.uploaded_file = None
    if 'placeholders' not in st.session_state:
        st.session_state.placeholders = []
    if 'filled_values' not in st.session_state:
        st.session_state.filled_values = {}
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'current_placeholder_index' not in st.session_state:
        st.session_state.current_placeholder_index = 0
    if 'doc_path' not in st.session_state:
        st.session_state.doc_path = None
    if 'chat_manager' not in st.session_state:
        st.session_state.chat_manager = ChatManager("AIzaSyBL03G1o4tvoVE7Y0fBZBrWJV4rf3UJiso")  # Uses AIzaSyBL03G1o4tvoVE7Y0fBZBrWJV4rf3UJiso from .env file
    if 'conversation_started' not in st.session_state:
        st.session_state.conversation_started = False
    if 'all_filled' not in st.session_state:
        st.session_state.all_filled = False


def process_uploaded_file(uploaded_file):
    """Process uploaded document and extract placeholders."""
    # Save uploaded file to temp location
    temp_dir = tempfile.mkdtemp()
    temp_path = os.path.join(temp_dir, uploaded_file.name)
    
    with open(temp_path, 'wb') as f:
        f.write(uploaded_file.getbuffer())
    
    # Parse document
    parser = DocParser(temp_path)
    placeholders = parser.extract_placeholders()
    
    # Store in session state
    st.session_state.doc_path = temp_path
    st.session_state.placeholders = placeholders
    st.session_state.filled_values = {}
    st.session_state.current_placeholder_index = 0
    st.session_state.conversation_started = False
    st.session_state.all_filled = False
    
    return placeholders


def start_conversation(chat_manager, placeholders):
    """Start the conversational placeholder filling."""
    if not st.session_state.conversation_started:
        welcome = chat_manager.generate_welcome_message(placeholders)
        st.session_state.chat_history.append({
            'role': 'assistant',
            'content': welcome
        })
        
        if placeholders:
            first_placeholder = placeholders[0]
            question = chat_manager.generate_field_question(first_placeholder, all_placeholders=placeholders)
            st.session_state.chat_history.append({
                'role': 'assistant',
                'content': question,
                'placeholder': first_placeholder
            })
        
        st.session_state.conversation_started = True


def handle_user_response(user_input, chat_manager):
    """Handle user's response to placeholder question."""
    if st.session_state.current_placeholder_index >= len(st.session_state.placeholders):
        return
    
    current_ph = st.session_state.placeholders[st.session_state.current_placeholder_index]
    
    # Validate input
    is_valid, message = chat_manager.validate_response(current_ph, user_input)
    
    if is_valid:
        # Store the value
        st.session_state.filled_values[current_ph['raw_text']] = user_input
        
        # Add to chat history
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_input
        })
        
        st.session_state.chat_history.append({
            'role': 'assistant',
            'content': message
        })
        
        # Move to next placeholder
        st.session_state.current_placeholder_index += 1
        
        if st.session_state.current_placeholder_index < len(st.session_state.placeholders):
            next_ph = st.session_state.placeholders[st.session_state.current_placeholder_index]
            question = chat_manager.generate_field_question(next_ph, all_placeholders=st.session_state.placeholders)
            st.session_state.chat_history.append({
                'role': 'assistant',
                'content': question,
                'placeholder': next_ph
            })
        else:
            # All placeholders filled
            st.session_state.all_filled = True
            summary = chat_manager.generate_summary(st.session_state.filled_values)
            st.session_state.chat_history.append({
                'role': 'assistant',
                'content': f"🎉 {summary}\n\nYou can now preview and download your completed document below!"
            })
    else:
        # Invalid input
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_input
        })
        st.session_state.chat_history.append({
            'role': 'assistant',
            'content': message
        })


def generate_filled_document():
    """Generate the filled document."""
    if not st.session_state.doc_path or not st.session_state.filled_values:
        return None
    
    # Create replacer
    replacer = DocReplacer(st.session_state.doc_path)
    
    # Replace placeholders
    replacer.replace_placeholders(st.session_state.filled_values)
    
    # Save to temp file
    output_path = replacer.save_to_temp(prefix="legal_filled_")
    
    return output_path


def main():
    """Main application function."""
    init_session_state()
    
    # Header
    st.markdown('<div class="main-header">⚖️ Legal Template Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">AI-powered conversational document filling</div>', unsafe_allow_html=True)
    
    # Main content area
    if not st.session_state.placeholders:
        # Document Upload
        st.header("📂 Upload Your Legal Template")
        uploaded_file = st.file_uploader(
            "Upload your legal template (.docx)",
            type=['docx'],
            help="Upload a Word document with placeholders like <<ClientName>>, {{Date}}, [STATE], or ___"
        )
        
        if uploaded_file is not None:
            if st.session_state.uploaded_file != uploaded_file.name:
                st.session_state.uploaded_file = uploaded_file.name
                with st.spinner("📖 Analyzing document..."):
                    placeholders = process_uploaded_file(uploaded_file)
                    st.success(f"✅ Found {len(placeholders)} placeholder(s)!")
                st.rerun()  # Force rerun to show chat interface
        
        # Welcome screen
        st.markdown("### 🎯 How it works")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**1️⃣ Upload**")
            st.markdown("Upload your legal template document")
        
        with col2:
            st.markdown("**2️⃣ Chat & Fill**")
            st.markdown("Chat with AI to fill all fields conversationally")
        
        with col3:
            st.markdown("**3️⃣ Download**")
            st.markdown("Get your completed document instantly")
        
        st.markdown("### 🤖 AI-Powered Experience")
        st.markdown("""
        This app uses **Google Gemini AI** to provide an intelligent, conversational experience:
        - Natural language understanding of your responses
        - Smart validation of field entries  
        - Context-aware follow-up questions
        - Professional guidance throughout the process
        """)
        
        st.markdown("### 📝 Supported placeholder formats")
        st.code("""
<<ClientName>>      - Double angle brackets
{{EffectiveDate}}   - Double curly braces
[LAW_STATE]         - Square brackets
____________        - Underscores (3 or more)
        """)
  
    else:
        # Check if AI is ready
        if not st.session_state.chat_manager or not st.session_state.chat_manager.is_available():
            st.error("❌ AI Assistant not available. Please set the GEMINI_API_KEY environment variable.")
            st.info("Set the GEMINI_API_KEY environment variable to enable the AI assistant.")
            return
        
        # Placeholder summary
        filled_count = len(st.session_state.filled_values)
        total_count = len(st.session_state.placeholders)
        progress = filled_count / total_count if total_count > 0 else 0
        
        st.progress(progress)
        st.caption(f"{filled_count} of {total_count} fields filled")
        
        with st.expander("View all fields"):
            for i, ph in enumerate(st.session_state.placeholders):
                is_filled = ph['raw_text'] in st.session_state.filled_values
                icon = "✅" if is_filled else "⏳"
                st.text(f"{icon} {ph['label']}")
        
        # Chat interface
        st.header("💬 AI Conversational Assistant")
        
        # Start conversation
        if not st.session_state.conversation_started:
            start_conversation(st.session_state.chat_manager, st.session_state.placeholders)
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.chat_history:
                with st.chat_message(message['role']):
                    st.markdown(message['content'])
        
        # Chat input (only if not all filled)
        if not st.session_state.all_filled:
            user_input = st.chat_input("Type your response here...")
            
            if user_input:
                handle_user_response(user_input, st.session_state.chat_manager)
                st.rerun()
        
        # Preview and download section
        if st.session_state.all_filled:
            st.divider()
            st.header("📄 Preview & Download")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("Document Preview")
                
                with st.spinner("Generating preview..."):
                    filled_doc_path = generate_filled_document()
                    
                    if filled_doc_path:
                        replacer = DocReplacer(filled_doc_path)
                        preview_text = replacer.get_preview_text()
                        
                        st.markdown(f'<div class="preview-box">{preview_text}</div>', unsafe_allow_html=True)
            
            with col2:
                st.subheader("Download")
                
                if filled_doc_path:
                    # Download DOCX
                    with open(filled_doc_path, 'rb') as f:
                        st.download_button(
                            label="📥 Download Completed Document",
                            data=f,
                            file_name=f"Legal_Document_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            use_container_width=True
                        )
                    
                    # Start over button
                    st.markdown("---")
                    if st.button("🔄 Start New Document", use_container_width=True):
                        # Clear session state
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                
                # Summary
                st.markdown("---")
                st.subheader("📊 Summary")
                st.metric("Fields Filled", len(st.session_state.filled_values))
                st.metric("Original File", st.session_state.uploaded_file)


if __name__ == "__main__":
    main()
