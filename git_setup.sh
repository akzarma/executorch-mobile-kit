#!/bin/bash
# Git setup script for pushing to GitHub

echo "🔧 Setting up Git repository..."

# Initialize git if not already initialized
if [ ! -d .git ]; then
    git init
    echo "✅ Git initialized"
else
    echo "⚠️  Git already initialized"
fi

# Create .gitignore if not exists (already should exist)
if [ ! -f .gitignore ]; then
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
*.egg-info/
dist/
build/

# Models
models/
*.pt
*.pte
*.bin
*.safetensors

# Data
transactions.db
*.db
*.db-journal

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
EOF
    echo "✅ .gitignore created"
fi

# Add all files
git add .
echo "✅ Files staged"

# Initial commit
git commit -m "Initial commit: On-Device Email Financial Extractor

- Privacy-first financial transaction extraction
- ExecuTorch + Qualcomm QNN acceleration
- 100% on-device processing
- Working demo with analytics
- Comprehensive documentation
- MIT License

Built for Cerebral Valley Hackathon"

echo "✅ Initial commit created"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎯 NEXT STEPS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1. Create a new repository on GitHub:"
echo "   https://github.com/new"
echo ""
echo "2. Name it: email-finance-extractor"
echo ""
echo "3. Add the remote and push:"
echo "   git remote add origin git@github.com:YOUR_USERNAME/email-finance-extractor.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "4. Add topics on GitHub:"
echo "   executorch, qualcomm, privacy, finance, edge-ai, hackathon"
echo ""
echo "5. Enable GitHub Pages (optional):"
echo "   Settings → Pages → Deploy from branch: main"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✨ Your project is ready to share!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"


