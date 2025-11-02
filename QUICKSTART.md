# 🚀 Quick Start Guide - Legal Template Assistant

## Getting Started in 3 Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Sample Templates (Optional)
```bash
python generate_templates.py
```

### 3. Run the Application
```bash
streamlit run app.py
```

The app will open at: **http://localhost:8501**

---

## 🔑 Setting Up Gemini AI (Optional)

1. **Get your free API key**: https://makersuite.google.com/app/apikey
2. **Enter it in the app sidebar** when prompted
3. Enjoy AI-powered conversational assistance!

> **Note**: The app works without an API key in basic mode with standard validation.

---

## 📝 How to Use

### Step 1: Upload Template
- Click **"Browse files"** in the sidebar
- Upload a `.docx` file with placeholders like:
  - `<<ClientName>>`
  - `{{EffectiveDate}}`
  - `[STATE]`
  - `____________`

### Step 2: Fill Fields
Choose one of two methods:

**Method A: Chat Interface** (Recommended)
- The AI asks for each field
- Type natural responses
- Get real-time validation

**Method B: Manual Entry** (Quick)
- Click "Manual Fill (Quick Entry)"
- Fill all fields at once
- Click "Save Manual Entries"

### Step 3: Download
- Preview your completed document
- Download as `.docx`
- (Optional) Convert to PDF

---

## 📄 Try the Sample Templates

We've included two ready-to-use templates:

1. **NDA Template** (`sample_templates/nda_template.docx`)
   - Non-Disclosure Agreement
   - 15+ placeholders
   - Professional format

2. **Service Agreement** (`sample_templates/service_agreement_template.docx`)
   - Comprehensive service contract
   - 20+ placeholders
   - Business-ready

---

## 🐳 Docker Quick Start

```bash
# Build
docker build -t legal-assistant .

# Run
docker run -p 8501:8501 legal-assistant
```

Access at: http://localhost:8501

---

## 🌐 Deploy to Streamlit Cloud

1. Push code to GitHub
2. Go to: https://share.streamlit.io
3. Connect your repository
4. Click **"Deploy"**
5. Done! 🎉

---

## 🆘 Common Issues

### Problem: Module not found
**Solution**: 
```bash
pip install -r requirements.txt --upgrade
```

### Problem: PDF conversion fails
**Solution**: Install LibreOffice
```bash
# Ubuntu/Debian
sudo apt-get install libreoffice

# macOS
brew install --cask libreoffice
```

### Problem: Gemini API error
**Solution**: 
- Check API key validity
- Try basic mode (works without API key)
- Check internet connection

---

## 💡 Tips

✅ Use descriptive placeholder names: `<<ClientFullLegalName>>` not `<<Name>>`

✅ Keep same format throughout: Choose `<<>>` or `{{}}` and stick with it

✅ Test with sample templates first

✅ Review preview before downloading

✅ Keep original templates backed up

---

## 📧 Need Help?

- **Issues**: [GitHub Issues](https://github.com/Kaushal2710/legal-draft-assistant/issues)
- **Documentation**: See README.md

---

**Happy Document Filling! ⚖️**
