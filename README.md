# ⚖️ Legal Template Assistant

An AI-powered Streamlit web application that helps you fill out legal document templates through an intuitive conversational interface.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Overview

Legal Template Assistant is a complete end-to-end solution for processing legal document templates. Upload a `.docx` file with placeholders, and the AI assistant will guide you through filling each field in a natural, conversational manner.

### ✨ Key Features

- 📄 **Smart Placeholder Detection**: Automatically identifies placeholders in multiple formats (`<<ClientName>>`, `{{Date}}`, `[STATE]`, `___`)
- 💬 **Conversational Interface**: Natural chat-based document filling powered by Google Gemini AI
- 🤖 **AI-Powered Assistance**: Intelligent field validation and suggestions
- 📋 **Manual Quick Entry**: Option to fill fields directly without chat
- 👁️ **Live Preview**: See your completed document before downloading
- 📥 **Multiple Export Formats**: Download as `.docx` or convert to PDF
- 🔒 **Privacy-First**: Documents processed locally, deleted after session
- 🎨 **Beautiful UI**: Modern, responsive design with progress tracking

## 🏗️ Architecture

```
legal-draft-assistant/
├── app.py                      # Main Streamlit application
├── utils/
│   ├── __init__.py
│   ├── doc_parser.py          # Document parsing & placeholder detection
│   ├── replacer.py            # Placeholder replacement & export
│   ├── chat_manager.py        # Conversational AI logic (Gemini)
│   └── validator.py           # Input validation utilities
├── sample_templates/
│   ├── nda_template.docx      # Sample NDA template
│   └── service_agreement_template.docx
├── generate_templates.py      # Script to generate sample templates
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker configuration
├── .streamlit/
│   └── config.toml           # Streamlit configuration
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager
- (Optional) Google Gemini API key for AI features
- (Optional) LibreOffice for PDF conversion

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Kaushal2710/legal-draft-assistant.git
   cd legal-draft-assistant
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate sample templates** (optional):
   ```bash
   python generate_templates.py
   ```

5. **Run the application**:
   ```bash
   streamlit run app.py
   ```

6. **Open your browser** to `http://localhost:8501`

### Using Gemini AI (Optional)

To enable AI-powered conversational features:

1. Get a free API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Enter your API key in the sidebar when running the app
3. The AI assistant will help guide you through filling fields

**Note**: Without an API key, the app works in basic mode with standard validation.

## 📖 Usage Guide

### Step 1: Upload Your Template

- Click "Browse files" in the sidebar
- Upload a `.docx` file with placeholders
- Supported formats:
  - `<<ClientName>>` - Double angle brackets
  - `{{EffectiveDate}}` - Double curly braces
  - `[LAW_STATE]` - Square brackets
  - `____________` - Underscores (3+)

### Step 2: Fill Fields

**Option A: Conversational Chat**
- The AI assistant will ask for each field
- Type your responses naturally
- Get validation and suggestions in real-time

**Option B: Manual Quick Entry**
- Expand "Manual Fill (Quick Entry)"
- Fill all fields directly
- Click "Save Manual Entries"

### Step 3: Preview & Download

- Review your completed document
- Download as `.docx`
- (Optional) Convert to PDF
- Start a new document anytime

## 🎨 Placeholder Formats

The app automatically detects these placeholder patterns:

| Format | Example | Use Case |
|--------|---------|----------|
| Double Angle | `<<ClientName>>` | Main content fields |
| Double Curly | `{{EffectiveDate}}` | Dynamic values |
| Square Brackets | `[LAW_STATE]` | Options/selections |
| Underscores | `____________` | Blank spaces |

## 🐳 Docker Deployment

### Build and Run with Docker

```bash
# Build the image
docker build -t legal-template-assistant .

# Run the container
docker run -p 8501:8501 legal-template-assistant
```

Access the app at `http://localhost:8501`

### Docker Compose (Optional)

Create a `docker-compose.yml`:

```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
    volumes:
      - ./sample_templates:/app/sample_templates
```

Run with:
```bash
docker-compose up
```

## ☁️ Cloud Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Set `GEMINI_API_KEY` in Secrets (if using AI)
5. Deploy!

### Railway

1. Install Railway CLI: `npm i -g @railway/cli`
2. Login: `railway login`
3. Initialize: `railway init`
4. Deploy: `railway up`
5. Add environment variables in Railway dashboard

### Other Platforms

The app works on any platform supporting Streamlit:
- Heroku
- Google Cloud Run
- AWS Elastic Beanstalk
- Azure App Service

## 🧪 Example Templates

Two sample templates are included:

### 1. Non-Disclosure Agreement (NDA)
Fields include:
- Effective Date
- Company Name & Address
- Recipient Name & Address
- Project Description
- Purpose
- Term Length
- Governing State
- Signatory Details

### 2. Service Agreement
Fields include:
- Effective Date
- Client & Provider Information
- Service Description
- Start/End Dates
- Payment Terms
- Termination Notice
- Liability Limits
- Jurisdiction

Generate these templates:
```bash
python generate_templates.py
```

## 🔧 Configuration

### Streamlit Settings

Edit `.streamlit/config.toml`:

```toml
[server]
port = 8501
enableCORS = false

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
```

### Environment Variables

Create a `.env` file:

```bash
GEMINI_API_KEY=your_api_key_here
STREAMLIT_SERVER_PORT=8501
```

## 🛡️ Security & Privacy

- ✅ Documents processed in memory
- ✅ Temporary files deleted after session
- ✅ No persistent storage of user data
- ✅ HTTPS recommended for production
- ⚠️ AI features send data to Gemini API
- ⚠️ Users warned before using AI features

## 🧩 Technology Stack

| Component | Technology |
|-----------|------------|
| **Frontend** | Streamlit |
| **Backend** | Python 3.10+ |
| **Document Processing** | python-docx |
| **AI Assistant** | Google Gemini AI |
| **PDF Conversion** | docx2pdf / LibreOffice |
| **Validation** | Custom validators + Gemini |
| **Deployment** | Docker, Streamlit Cloud |

## 📋 API Reference

### DocParser

```python
from utils.doc_parser import DocParser

parser = DocParser('template.docx')
placeholders = parser.extract_placeholders()
# Returns: [{'id': 'ph_0', 'raw_text': '<<Name>>', 'label': 'Name', ...}]
```

### DocReplacer

```python
from utils.replacer import DocReplacer

replacer = DocReplacer('template.docx')
replacer.replace_placeholders({'<<Name>>': 'John Doe'})
replacer.save('output.docx')
```

### ChatManager

```python
from utils.chat_manager import ChatManager

chat = ChatManager(api_key='YOUR_KEY')
question = chat.generate_field_question(placeholder)
is_valid, msg = chat.validate_response(placeholder, user_input)
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Troubleshooting

### PDF Conversion Issues

**Problem**: PDF conversion fails

**Solution**: Install LibreOffice:
```bash
# Ubuntu/Debian
sudo apt-get install libreoffice

# macOS
brew install --cask libreoffice

# Windows
# Download from: https://www.libreoffice.org/download/
```

### Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**: Reinstall dependencies:
```bash
pip install -r requirements.txt --force-reinstall
```

### API Key Issues

**Problem**: Gemini API not working

**Solution**:
1. Verify API key is valid
2. Check internet connection
3. Ensure API quotas not exceeded
4. Try basic mode (works without API)

## 📧 Support

- **Issues**: [GitHub Issues](https://github.com/Kaushal2710/legal-draft-assistant/issues)
- **Email**: [Your contact email]
- **Documentation**: This README

## 🌟 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Powered by [Google Gemini AI](https://ai.google.dev)
- Document processing by [python-docx](https://python-docx.readthedocs.io)

## 📊 Roadmap

- [ ] Multi-language support
- [ ] Template marketplace
- [ ] Advanced field types (dates, dropdowns)
- [ ] Version control for documents
- [ ] Collaborative editing
- [ ] E-signature integration
- [ ] Custom placeholder patterns
- [ ] Batch processing

## 💡 Tips & Best Practices

1. **Placeholder Naming**: Use descriptive names like `<<ClientFullLegalName>>` instead of `<<Name>>`
2. **Consistency**: Use the same placeholder format throughout your template
3. **Testing**: Test with sample templates first
4. **Backup**: Keep original templates backed up
5. **Review**: Always review the preview before downloading

---

**Made with ❤️ for the legal community**

**Star ⭐ this repository if you find it helpful!**