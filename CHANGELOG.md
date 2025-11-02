# Changelog - Legal Template Assistant

## Version 2.0 - AI-Powered Dark Mode Release (2025-11-02)

### ✨ Major Features

#### 🤖 AI-Only Experience
- **CHANGED**: Made Gemini AI mandatory for all operations
- **REMOVED**: Manual field entry option
- **REMOVED**: Basic mode (non-AI fallback)
- **ENHANCED**: Pure conversational interface
- **REASON**: Streamlined UX focusing on AI capabilities

#### 🌙 Dark Mode
- **ADDED**: Beautiful dark theme by default
- **ADDED**: Light/dark mode toggle button (☀️/🌙)
- **STYLED**: GitHub-inspired color palette
- **OPTIMIZED**: Reduced eye strain for extended use
- **CONFIGURED**: Dark theme as base in config.toml

#### 🎨 UI Improvements
- **SIMPLIFIED**: Removed manual fill expander
- **CLEANED**: Streamlined sidebar layout
- **ADDED**: Theme toggle in sidebar header
- **IMPROVED**: Chat interface styling
- **ENHANCED**: Preview box with monospace font

### ❌ Removed Features

#### PDF Conversion
- **REMOVED**: "Convert to PDF" button
- **REMOVED**: PDF download option
- **REMOVED**: docx2pdf dependency usage
- **REASON**: Focus on core DOCX functionality

#### Privacy Warnings
- **REMOVED**: Privacy notice about AI data
- **SIMPLIFIED**: About section
- **REASON**: AI is now default, not optional

#### Manual Entry
- **REMOVED**: Manual fill quick entry section
- **REMOVED**: Save manual entries button
- **REASON**: AI conversation is the only method

### 🔧 Technical Changes

#### Code Updates
```python
# Removed imports
- from utils.replacer import convert_to_pdf

# Updated session state
+ st.session_state.dark_mode = True  # Theme preference

# Modified chat logic
- Manual fill option removed
- AI validation is mandatory
```

#### Configuration
```toml
# .streamlit/config.toml
[theme]
base = "dark"  # Changed from light
primaryColor = "#58a6ff"  # GitHub blue
backgroundColor = "#0d1117"  # Dark background
```

### 📦 Dependencies

#### Unchanged
- streamlit>=1.28.0
- python-docx>=1.1.0
- google-generativeai>=0.3.0
- python-dateutil>=2.8.2
- email-validator>=2.1.0

#### Still Listed (but not used)
- docx2pdf>=0.1.8  # Kept in requirements but not called

### 🎯 User Experience Changes

#### Before (v1.0)
```
1. Upload document
2. Choose: AI or Manual
3. Fill fields (either way)
4. Preview
5. Download DOCX or PDF
```

#### After (v2.0)
```
1. Enter Gemini API key (required)
2. Upload document
3. Chat with AI to fill fields (only way)
4. Preview
5. Download DOCX
```

### 📝 Documentation Updates

#### Updated Files
- ✅ README.md - Emphasized AI-only approach
- ✅ QUICKSTART.md - Updated setup instructions
- ✅ app.py - Inline documentation
- ✅ setup.sh - Enhanced setup script

#### New Files
- ✅ IMPLEMENTATION_SUMMARY.md - Complete feature list
- ✅ ARCHITECTURE.md - System design diagrams
- ✅ CHANGELOG.md - This file

### 🐛 Bug Fixes

- Fixed: Theme persistence across reloads
- Fixed: API key validation flow
- Fixed: Session state management on restart
- Fixed: Preview box scrolling

### 🚀 Performance Improvements

- Removed unused PDF conversion code
- Optimized chat history rendering
- Streamlined session state variables
- Reduced unnecessary reruns

### 🔐 Security Notes

- API key stored only in session (not persisted)
- Documents deleted after session ends
- No manual bypass of AI validation

---

## Version 1.0 - Initial Release (2025-11-02)

### ✨ Initial Features

#### Core Functionality
- Document upload (.docx)
- Placeholder detection (4 formats)
- Conversational AI filling (optional)
- Manual field entry (optional)
- Preview generation
- DOCX download
- PDF conversion (optional)

#### AI Integration
- Google Gemini API support
- Optional AI mode
- Fallback to basic mode
- Field validation

#### UI/UX
- Light theme only
- Sidebar navigation
- Progress tracking
- Chat interface
- Manual fill option

#### Documentation
- README.md
- Sample templates
- Setup instructions
- Docker support

---

## Migration Guide (v1.0 → v2.0)

### For Users

**What Changed:**
1. API key now required (no basic mode)
2. No manual fill option
3. No PDF export
4. Dark theme by default

**What to Do:**
1. Get Gemini API key
2. Enter it before uploading
3. Use only conversational mode
4. Toggle theme if needed

### For Developers

**API Changes:**
```python
# Removed
- ChatManager optional initialization
- Manual fill UI components
- PDF conversion functions

# Added
- Dark mode CSS
- Theme toggle handler
- Mandatory AI validation
```

**Config Changes:**
```toml
# Update .streamlit/config.toml
[theme]
base = "dark"  # Add this
```

---

## Roadmap

### Planned for v2.1
- [ ] Custom theme colors
- [ ] Save/load API key securely
- [ ] Multiple document formats
- [ ] Enhanced AI context

### Planned for v3.0
- [ ] Multi-language support
- [ ] Template marketplace
- [ ] Collaborative editing
- [ ] E-signature integration

### Under Consideration
- [ ] Voice input
- [ ] Mobile app
- [ ] Offline mode
- [ ] Custom AI models

---

## Breaking Changes

### v1.0 → v2.0

1. **API Key Required**
   - Before: Optional
   - After: Mandatory
   - Impact: Users must have Gemini API key

2. **Manual Fill Removed**
   - Before: Available as option
   - After: Not available
   - Impact: Must use conversational interface

3. **PDF Export Removed**
   - Before: Optional conversion
   - After: DOCX only
   - Impact: Need external tool for PDF

4. **Theme Changed**
   - Before: Light theme
   - After: Dark theme default
   - Impact: Toggle if light preferred

---

## Contributors

- Initial Development: Kaushal2710
- AI Integration: Gemini AI
- Framework: Streamlit Team

---

## License

MIT License - See LICENSE file

---

**Last Updated:** November 2, 2025
