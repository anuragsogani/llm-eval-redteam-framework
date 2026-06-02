#!/bin/bash
# Exit immediately if a command exits with a non-zero status
set -e

echo "=== Initializing Local Git Repository ==="
git init

echo "=== Staging project files ==="
git add .

echo "=== Creating first commit ==="
git commit -m "feat: initial commit of production-grade LLM Evaluation & Red-Teaming Framework"

echo "=== Done! ==="
echo ""
echo "To push this to your GitHub, run:"
echo "  git remote add origin <your-github-repo-url>"
echo "  git branch -M main"
echo "  git push -u origin main"
