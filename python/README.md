# 🚫 no-emojis (Python)

[![PyPI version](https://badge.fury.io/py/no-emojis.svg)](https://badge.fury.io/py/no-emojis)
[![Python versions](https://img.shields.io/pypi/pyversions/no-emojis.svg)](https://pypi.python.org/pypi/no-emojis/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A beautiful, professional command-line tool built with Python and `rich` to recursively remove all emojis from files in a directory, or lint them in CI/CD pipelines.

![Demo](https://via.placeholder.com/800x400.png?text=Terminal+Demo+Here)

## ✨ Features
- 🚀 **Fast & Recursive:** Scans all text files in your project.
- 🎨 **Beautiful UI:** Polished terminal experience using `rich`.
- 🛡️ **CI/CD Ready:** Use `--check` to fail builds if emojis are detected.
- 🧠 **Smart Ignoring:** Automatically skips `.git`, `venv`, `node_modules`, and binary files.

## 📦 Installation

```bash
pip install no-emojis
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

To build and publish this package to PyPI:
```bash
pip install build twine
python -m build
twine upload dist/*
```
