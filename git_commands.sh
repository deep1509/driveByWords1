#!/bin/bash
# Quick Git Setup Commands for Drive by Words

echo "🚀 Git Setup for Drive by Words"
echo "================================"
echo ""

# Navigate to correct directory
cd "/Users/deeppatel/Library/Mobile Documents/com~apple~CloudDocs/Academics/UTS/Sem 4/Reinforcement Learning/Assignment3/DriveByWords_Updated/drive-by-words"

echo "📍 Current directory:"
pwd
echo ""

# Remove lock file if exists
rm -f .git/index.lock

# Add all files
echo "📦 Adding files to git..."
git add -A

# Show status
echo ""
echo "📊 Git status:"
git status
echo ""

# Commit
echo "💾 Creating commit..."
git commit -m "Initial commit: Drive by Words - AI Conversational Driving System

Features:
- 3 driving modes (Aggressive, Careful, Efficient)
- OpenAI GPT-4 chatbot for natural language control
- Beautiful modern Gradio UI
- Trained PPO model integration
- Comprehensive documentation
- Fast lazy loading"

echo ""
echo "✅ Commit created!"
echo ""
echo "🌐 Next steps:"
echo "1. Create repo on GitHub: https://github.com/new"
echo "   Name: drive-by-words"
echo "   Description: AI-Powered Conversational Autonomous Driving"
echo ""
echo "2. Then run these commands:"
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/drive-by-words.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "Replace YOUR_USERNAME with your actual GitHub username!"

