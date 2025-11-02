# Legal Template Assistant - Architecture & Flow

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     STREAMLIT WEB INTERFACE                      │
│                        (Dark Mode UI)                            │
└─────────────────────────────────────────────────────────────────┘
                                 │
                ┌────────────────┴────────────────┐
                │                                 │
        ┌───────▼────────┐              ┌────────▼────────┐
        │    SIDEBAR     │              │   MAIN AREA     │
        │                │              │                 │
        │  - API Key     │              │  - Chat UI      │
        │  - Upload      │              │  - Preview      │
        │  - Progress    │              │  - Download     │
        │  - Theme       │              │                 │
        └───────┬────────┘              └────────┬────────┘
                │                                 │
                └────────────┬────────────────────┘
                             │
                ┌────────────▼───────────────┐
                │   SESSION STATE MANAGER    │
                │                            │
                │  - placeholders            │
                │  - filled_values           │
                │  - chat_history            │
                │  - conversation_started    │
                │  - dark_mode               │
                └────────────┬───────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
┌───────▼────────┐  ┌────────▼────────┐  ┌──────▼──────┐
│  DocParser     │  │  ChatManager    │  │  DocReplacer│
│                │  │                 │  │             │
│ - Extract      │  │ - AI Questions  │  │ - Replace   │
│   placeholders │  │ - Validate      │  │   values    │
│ - Detect       │  │ - Conversations │  │ - Generate  │
│   patterns     │  │                 │  │   output    │
└────────────────┘  └────────┬────────┘  └─────────────┘
                             │
                    ┌────────▼────────┐
                    │  GEMINI AI API  │
                    │                 │
                    │ - NLP           │
                    │ - Validation    │
                    │ - Context       │
                    └─────────────────┘
```

## 🔄 User Flow Diagram

```
START
  │
  ├─► 1. Open App (Dark Mode)
  │         │
  │         ├─► Enter Gemini API Key
  │         │
  │         ├─► Upload .docx Template
  │         │
  │         └─► AI Analyzes Document
  │                   │
  │                   ├─► Detects Placeholders
  │                   │   (<<>>, {{}}, [], ___)
  │                   │
  ▼                   ▼
  │         2. Conversational Filling
  │                   │
  │         ┌─────────▼─────────┐
  │         │  AI: "What is     │
  │         │   ClientName?"    │
  │         └─────────┬─────────┘
  │                   │
  │         ┌─────────▼─────────┐
  │         │  User: "Acme      │
  │         │   Corporation"    │
  │         └─────────┬─────────┘
  │                   │
  │         ┌─────────▼─────────┐
  │         │  AI: ✅ Validates │
  │         │  AI: Next field?  │
  │         └─────────┬─────────┘
  │                   │
  │         [Repeat for all fields]
  │                   │
  ▼                   ▼
  │         3. All Fields Complete
  │                   │
  │                   ├─► Generate Preview
  │                   │
  │                   ├─► Show Download Button
  │                   │
  │                   └─► User Downloads .docx
  │
END
```

## 🎨 UI Component Structure

```
┌──────────────────────────────────────────────────────────────┐
│  HEADER: Legal Template Assistant 🔐                         │
│  (AI-powered conversational document filling)                │
└──────────────────────────────────────────────────────────────┘
┌─────────────────┬────────────────────────────────────────────┐
│    SIDEBAR      │           MAIN CONTENT AREA                │
│                 │                                            │
│ ⚖️ Title        │  ┌──────────────────────────────────────┐ │
│                 │  │  💬 AI Conversational Assistant      │ │
│ 🌙 Theme Toggle │  │                                      │ │
│ ☀️/🌙 Button    │  │  [Chat Message - Assistant]          │ │
│                 │  │  "What is the Client's full name?"  │ │
│ ───────────     │  │                                      │ │
│                 │  │  [Chat Message - User]               │ │
│ 📂 Upload       │  │  "Acme Corporation"                  │ │
│ [Browse files]  │  │                                      │ │
│                 │  │  [Chat Message - Assistant]          │ │
│ ───────────     │  │  "✅ Got it! What is the date?"      │ │
│                 │  │                                      │ │
│ 🤖 AI Config    │  │  [Input Box]                         │ │
│ [API Key: ***]  │  │  "Type your response here..."        │ │
│ ✅ AI Ready     │  └──────────────────────────────────────┘ │
│                 │                                            │
│ ───────────     │  ┌──────────────────────────────────────┐ │
│                 │  │  📄 Preview & Download               │ │
│ 📋 Progress     │  │                                      │ │
│ [████████░░] 8/10│  │  [Document Preview Box]             │ │
│                 │  │                                      │ │
│ ✅ Field 1      │  │  [📥 Download Completed Document]   │ │
│ ✅ Field 2      │  │  [🔄 Start New Document]            │ │
│ ⏳ Field 3      │  │                                      │ │
│                 │  │  📊 Summary: 10 fields filled        │ │
│ ───────────     │  └──────────────────────────────────────┘ │
│                 │                                            │
│ ℹ️ About        │                                            │
└─────────────────┴────────────────────────────────────────────┘
```

## 🔐 Security & Data Flow

```
User Computer
     │
     ├─► Upload .docx ──────────► Temp Storage (RAM)
     │                                 │
     ├─► Enter API Key ───────────► Session State
     │                                 │
     ├─► User Input ───────────────► Gemini API (Cloud)
     │                                 │
     │                            ┌────▼────┐
     │                            │ AI      │
     │                            │ Process │
     │                            └────┬────┘
     │                                 │
     ├─◄ AI Response ◄────────────────┘
     │
     ├─► Generate Doc ──────────► Temp File
     │                                 │
     └─◄ Download ◄───────────────────┘
                                      │
                              [Auto Delete on Exit]
```

## 📋 Placeholder Detection Flow

```
Input: .docx File
      │
      ├─► Parse with python-docx
      │         │
      │         ├─► Extract Paragraphs
      │         ├─► Extract Tables
      │         └─► Extract Headers/Footers
      │
      ├─► Apply Regex Patterns
      │         │
      │         ├─► Pattern 1: <<ClientName>>
      │         ├─► Pattern 2: {{EffectiveDate}}
      │         ├─► Pattern 3: [LAW_STATE]
      │         └─► Pattern 4: ____________
      │
      ├─► Create Placeholder Objects
      │         │
      │         ├─► ID: ph_0, ph_1, ph_2...
      │         ├─► Raw Text: <<ClientName>>
      │         ├─► Label: "Client Name"
      │         ├─► Location: paragraph_5
      │         └─► Type: angle_brackets
      │
      └─► Return List of Placeholders
              │
              └─► Feed to AI for Questions
```

## 🤖 AI Conversation Flow

```
Placeholder List
      │
      ├─► Generate Welcome Message
      │         │
      │         └─► "Found 10 fields. Let's fill them!"
      │
      ├─► For Each Placeholder:
      │         │
      │         ├─► AI: Generate Question
      │         │    "What is the Client Name?"
      │         │
      │         ├─► User: Provides Answer
      │         │    "Acme Corporation"
      │         │
      │         ├─► AI: Validate Response
      │         │    - Check format
      │         │    - Verify completeness
      │         │    - Context awareness
      │         │
      │         ├─► If Valid:
      │         │    ├─► Store value
      │         │    ├─► Confirmation message
      │         │    └─► Move to next field
      │         │
      │         └─► If Invalid:
      │              ├─► Error message
      │              └─► Ask again
      │
      └─► All Complete
            │
            └─► Generate Summary
                "All 10 fields filled! Preview below."
```

## 🎯 Key Interactions

### 1. API Key Entry
```
User enters key → Validate → Initialize Gemini → Enable features
```

### 2. Document Upload
```
Upload file → Parse → Detect placeholders → Start conversation
```

### 3. Field Filling
```
AI asks → User responds → Validate → Store → Next field
```

### 4. Document Generation
```
All filled → Replace placeholders → Generate preview → Download
```

---

**This architecture ensures:**
- ✅ Smooth user experience
- ✅ AI-powered intelligence
- ✅ Secure data handling
- ✅ Fast performance
- ✅ Easy maintenance
