#!/usr/bin/env node

import fs from 'fs';
import path from 'path';
import picocolors from 'picocolors';
import { createSpinner } from 'nanospinner';

const args = process.argv.slice(2);
const checkOnly = args.includes('--check');
let targetDir = args.find(arg => arg !== '--check') || '.';

targetDir = path.resolve(targetDir);

if (!fs.existsSync(targetDir)) {
  console.error(picocolors.red(`Error: Path '${targetDir}' does not exist.`));
  process.exit(1);
}

const IGNORE_DIRS = new Set(['.git', 'node_modules', 'dist', 'build', 'venv', '.venv', '.idea', '.vscode']);
const regex = /[\p{Emoji_Presentation}\p{Extended_Pictographic}]/gu;

let hasEmojis = false;
let filesToProcess = [];

// Step 1: Find files
const findSpinner = createSpinner('Scanning for files...').start();

function traverse(dir) {
  try {
    const files = fs.readdirSync(dir);
    for (const file of files) {
      if (IGNORE_DIRS.has(file)) continue;
      const fullPath = path.join(dir, file);
      try {
        const stat = fs.statSync(fullPath);
        if (stat.isDirectory()) {
          traverse(fullPath);
        } else if (stat.isFile()) {
          filesToProcess.push(fullPath);
        }
      } catch (e) {}
    }
  } catch (err) {
    if (err.code === 'ENOTDIR') filesToProcess.push(dir);
  }
}

try {
  const stat = fs.statSync(targetDir);
  if (stat.isFile()) {
    filesToProcess.push(targetDir);
  } else {
    traverse(targetDir);
  }
  findSpinner.success({ text: picocolors.green(`Found ${filesToProcess.length} files to scan.`) });
} catch (err) {
  findSpinner.error({ text: picocolors.red(err.message) });
  process.exit(1);
}

if (filesToProcess.length === 0) {
  console.log(picocolors.yellow('No files found to process.'));
  process.exit(0);
}

// Step 2: Process files
const processSpinner = createSpinner('Processing files...').start();

for (const filePath of filesToProcess) {
  try {
    const content = fs.readFileSync(filePath, 'utf8');
    if (content.includes('\0')) continue; // Skip likely binary

    const matches = content.match(regex);
    if (matches && matches.length > 0) {
      hasEmojis = true;
      if (checkOnly) {
        processSpinner.error({ text: picocolors.red(`File contains emoji: ${filePath}`) });
        processSpinner.start();
      } else {
        const result = content.replace(regex, '');
        fs.writeFileSync(filePath, result, 'utf8');
        processSpinner.success({ text: picocolors.green(`Removed emojis from: ${filePath}`) });
        processSpinner.start();
      }
    }
  } catch (err) {}
}

console.log('');
if (checkOnly && hasEmojis) {
  processSpinner.error({ text: picocolors.bgRed(picocolors.white(' 💥 Emojis were found! Exiting with code 1. ')) });
  process.exit(1);
} else if (checkOnly) {
  processSpinner.success({ text: picocolors.green('✨ No emojis found. All clear!') });
  process.exit(0);
} else {
  processSpinner.success({ text: picocolors.green('✨ Done processing files!') });
  process.exit(0);
}
