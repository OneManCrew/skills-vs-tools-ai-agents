#!/bin/bash
echo "=== Environment Check ==="

# Node.js
if command -v node &> /dev/null; then
    NODE_VERSION=$(node -v)
    echo "✅ Node.js: $NODE_VERSION"
else
    echo "❌ Node.js not found. Install via: https://nodejs.org"
fi

# pnpm
if command -v pnpm &> /dev/null; then
    PNPM_VERSION=$(pnpm -v)
    echo "✅ pnpm: $PNPM_VERSION"
else
    echo "❌ pnpm not found. Install via: npm install -g pnpm"
fi

# Docker
if command -v docker &> /dev/null; then
    echo "✅ Docker: $(docker -v | cut -d' ' -f3 | tr -d ',')"
else
    echo "❌ Docker not found. Install via: https://docker.com"
fi

# Git
if command -v git &> /dev/null; then
    echo "✅ Git: $(git --version | cut -d' ' -f3)"
else
    echo "❌ Git not found"
fi

echo "========================="
