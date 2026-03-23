import os
import argparse
import sys
import fnmatch
from typing import List
import emoji
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn

console = Console()

def get_ignore_patterns(root_dir: str) -> List[str]:
    # Common directories and files to ignore
    patterns = ['.git', 'node_modules', '__pycache__', 'venv', '.env', '.venv', 'dist', 'build', '.tox', '.idea', '.vscode']
    gitignore_path = os.path.join(root_dir, '.gitignore')
    if os.path.isfile(gitignore_path):
        with open(gitignore_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    patterns.append(line)
    return patterns

def is_ignored(path: str, root_dir: str, patterns: List[str]) -> bool:
    rel_path = os.path.relpath(path, root_dir)
    parts = rel_path.split(os.sep)
    for part in parts:
        for pattern in patterns:
            if fnmatch.fnmatch(part, pattern):
                return True
    return False

def process_file(filepath: str, check_only: bool) -> bool:
    """Returns True if file contained emojis and was processable."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
        # Skip binary files or directories/missing files
        return False

    if emoji.emoji_count(content) > 0:
        if check_only:
            console.print(f"[bold red]❌ File contains emoji:[/bold red] {filepath}")
            return True
        else:
            new_content = emoji.replace_emoji(content, replace='')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            console.print(f"[bold green]✔ Removed emojis from:[/bold green] {filepath}")
            return True
            
    return False

def main():
    parser = argparse.ArgumentParser(description="Remove emojis from all files in a directory.")
    parser.add_argument('directory', nargs='?', default='.', help="Directory or file to process (default: current directory)")
    parser.add_argument('--check', action='store_true', help="Check for emojis without modifying files (exits with 1 if found)")
    
    args = parser.parse_args()
    directory = os.path.abspath(args.directory)
    
    if not os.path.isdir(directory) and not os.path.isfile(directory):
        console.print(f"[bold red]Error:[/bold red] '{directory}' is not a valid path.")
        sys.exit(1)

    patterns = get_ignore_patterns(directory) if os.path.isdir(directory) else []
    
    has_emojis = False
    files_to_process = []
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        progress.add_task(description="Scanning for files...", total=None)
        if os.path.isfile(directory):
            files_to_process.append(directory)
        else:
            for dirpath, dirnames, filenames in os.walk(directory):
                # filter directories in place
                dirnames[:] = [d for d in dirnames if not is_ignored(os.path.join(dirpath, d), directory, patterns)]
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    if not is_ignored(filepath, directory, patterns):
                        files_to_process.append(filepath)

    if not files_to_process:
        console.print("[bold yellow]No files found to process.[/bold yellow]")
        sys.exit(0)

    with Progress(
        "[progress.description]{task.description}",
        BarColumn(),
        "[progress.percentage]{task.percentage:>3.0f}%",
        TimeElapsedColumn(),
    ) as progress:
        task = progress.add_task("Processing files...", total=len(files_to_process))
        for filepath in files_to_process:
            if process_file(filepath, args.check):
                has_emojis = True
            progress.advance(task)

    console.print()
    if args.check and has_emojis:
        console.print("[bold red]💥 Emojis were found! Exiting with code 1.[/bold red]")
        sys.exit(1)
    elif args.check:
        console.print("[bold green]✨ No emojis found. All clear![/bold green]")
        sys.exit(0)
    else:
        console.print("[bold green]✨ Done processing files![/bold green]")

if __name__ == '__main__':
    main()
