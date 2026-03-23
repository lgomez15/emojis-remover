# 🚫 no-emojis-cli (Node.js)

[![npm version](https://badge.fury.io/js/no-emojis-cli.svg)](https://badge.fury.io/js/no-emojis-cli)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A beautiful, professional Node.js command-line tool built with `nanospinner` and `picocolors` to recursively remove all emojis from files, or lint them in CI/CD pipelines.

![Demo](https://via.placeholder.com/800x400.png?text=Terminal+Demo+Here)

## ✨ Features
- 🚀 **Fast & Recursive:** Scans all text files in your project.
- 🎨 **Beautiful UI:** Polished terminal experience with spinners and colors.
- 🛡️ **CI/CD Ready:** Use `--check` to fail builds if emojis are detected.
- 🧠 **Smart Ignoring:** Automatically skips `.git`, `node_modules`, `dist`, and binary files.

## 📦 Installation

Install globally via npm:
```bash
npm install -g no-emojis-cli
```
Or run directly using npx:
```bash
npx no-emojis-cli
```

## 🚀 Usage

**Remove emojis from the current directory (Fix Mode):**
```bash
no-emojis
```

**Remove emojis from a specific directory:**
```bash
no-emojis ./src
```

**Run as a Linter (Check Mode):**
Returns exit code `1` if any files contain emojis. Perfect for CI/CD pipelines.
```bash
no-emojis --check
```

## 🛠️ Development & Publishing

To publish this package to npm:
```bash
npm login
npm publish
```
