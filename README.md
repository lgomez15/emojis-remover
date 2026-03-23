# 🚫 No Emojis CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

A professional command-line tool suite to recursively strip emojis from all files in a repository. It can also act as a linter checking for the existence of emojis in CI/CD pipelines.

We provide two identical implementations packaged for different ecosystems. Choose the one that best fits your workflow!

## ✨ Features
- **Auto-Fix Mode:** Automatically remove all emojis from your codebase.
- **Lint/Check Mode:** Verify that no emojis exist in your files (`--check`), returning a non-zero exit code if any are found.
- **Smart Ignore:** Automatically ignores binary files and common directories (`.git`, `node_modules`, `venv`, etc.).
- **Polished UI:** Beautiful terminal outputs with progress spinners and colored summaries.

## 📦 Packages

### [Node.js / npm](./node)
If you are working in a JavaScript/TypeScript environment, use our npm package!
```bash
npx no-emojis-cli
# or install globally
npm i -g no-emojis-cli
```
👉 **[Read the Node.js Docs](./node/README.md)**

### [Python / PyPI](./python)
If you are working in a Python environment, use our PyPI package!
```bash
pip install no-emojis
no-emojis
```
👉 **[Read the Python Docs](./python/README.md)**

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📝 License
This project is licensed under the MIT License.
