#!/bin/bash
# Installation and Launch Script for Drive by Words

echo "============================================================"
echo "🚗  DRIVE BY WORDS - Installation & Setup"
echo "============================================================"
echo ""

# Check if we're in the right directory
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: requirements.txt not found"
    echo "Please run this script from the drive-by-words directory"
    exit 1
fi

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
else
    echo "⚠️  No virtual environment found. Using system Python."
    echo "   Consider creating one with: python3 -m venv venv"
fi

# Check Python version
echo ""
echo "🐍 Checking Python version..."
python3 --version

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
echo "   This may take a few minutes..."
echo ""
pip install -r requirements.txt

# Check if .env exists
echo ""
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "   Creating .env from template..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "   ✅ Created .env file"
        echo ""
        echo "   🔑 IMPORTANT: Edit .env and add your OpenAI API key!"
        echo "      Get your key from: https://platform.openai.com/api-keys"
        echo ""
        read -p "   Press Enter to continue (or Ctrl+C to exit and set up API key)..."
    fi
else
    echo "✅ .env file found"
fi

# Run system tests
echo ""
echo "🧪 Running system tests..."
python3 test_system.py

# Check test result
if [ $? -eq 0 ]; then
    echo ""
    echo "============================================================"
    echo "🎉  ALL TESTS PASSED! Ready to launch."
    echo "============================================================"
    echo ""
    read -p "Press Enter to launch the UI..."
    
    # Launch UI
    echo ""
    echo "🚀 Launching Drive by Words UI..."
    python3 launch_ui.py
else
    echo ""
    echo "============================================================"
    echo "⚠️  Some tests failed. Please check the output above."
    echo "============================================================"
    echo ""
    echo "Common fixes:"
    echo "  1. Make sure all dependencies are installed"
    echo "  2. Check that .env file has valid OpenAI API key"
    echo "  3. Try: pip install -r requirements.txt"
    echo ""
    exit 1
fi

