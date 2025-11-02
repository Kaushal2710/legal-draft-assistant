#!/bin/bash

# Legal Template Assistant Setup Script

echo "⚖️  Legal Template Assistant Setup"
echo "=================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10 or higher."
    exit 1
fi

python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
echo "✓ Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip -q

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt -q

# Generate sample templates
echo "📄 Generating sample templates..."
python generate_templates.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 Next steps:"
echo "   1. Get your Gemini API key from: https://makersuite.google.com/app/apikey"
echo "   2. Run: streamlit run app.py"
echo "   3. Enter your API key in the sidebar"
echo "   4. Upload a template and start chatting!"
echo ""
echo "💡 Tip: Try the sample templates in sample_templates/ folder"
echo ""
