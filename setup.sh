#!/bin/bash
# Quick Setup Script for AI Project Starter Kit

set -e

echo "🚀 AI Project Starter Kit - Quick Setup"
echo "======================================="
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+"
    exit 1
fi
echo "✅ Python 3 found: $(python3 --version)"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "⚠️  Docker is not installed. Please install Docker for full functionality."
    echo "   Continuing without Docker..."
else
    echo "✅ Docker found: $(docker --version)"
fi

# Check Git
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git."
    exit 1
fi
echo "✅ Git found: $(git --version)"

# Check Node.js (optional)
if ! command -v node &> /dev/null; then
    echo "⚠️  Node.js is not installed. Required for web/mobile projects."
else
    echo "✅ Node.js found: $(node --version)"
fi

echo ""
echo "📦 Setting up AI Project Starter Kit..."

# Make scripts executable
chmod +x scripts/init-project.py

# Create alias for easy access (optional)
echo ""
read -p "Would you like to add 'ai-create-project' command to your shell? (y/N): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    SHELL_RC=""
    if [ -n "$ZSH_VERSION" ]; then
        SHELL_RC="$HOME/.zshrc"
    elif [ -n "$BASH_VERSION" ]; then
        SHELL_RC="$HOME/.bashrc"
    fi
    
    if [ -n "$SHELL_RC" ]; then
        echo "alias ai-create-project='python3 $(pwd)/scripts/init-project.py'" >> "$SHELL_RC"
        echo "✅ Alias added to $SHELL_RC"
        echo "   Run 'source $SHELL_RC' or restart your terminal to use it."
    fi
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "📚 How to use:"
echo "1. Create a new project:"
echo "   python3 scripts/init-project.py my-app web"
echo ""
echo "2. Available project types:"
echo "   - web        : Web Application (Next.js + Supabase)"
echo "   - api        : API Service (FastAPI)"
echo "   - mobile     : Mobile App (React Native)"
echo "   - desktop    : Desktop App (Electron)"
echo "   - cli        : CLI Tool"
echo "   - microservice : Microservice"
echo ""
echo "3. After creation, navigate to your project and run:"
echo "   cd my-app"
echo "   make dev"
echo ""
echo "🤖 Happy coding with AI!"
