"""
File Management Automation Script
===================================
Automates the repetitive task of organizing a messy directory by:
  - Scanning all files in a source folder
  - Categorizing them by extension
  - Moving them into neatly named subfolders
  - Generating a summary report of what was done

Usage:
    python automate_file_manager.py                  # organizes current directory
    python automate_file_manager.py /path/to/folder  # organizes specified folder
"""

import os
import shutil
import sys
from datetime import datetime
from collections import defaultdict


# ── Category → extensions mapping ──────────────────────────────────────────
FILE_CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
    "Videos":     [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv", ".webm"],
    "Audio":      [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents":  [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".md"],
    "Spreadsheets": [".xls", ".xlsx", ".csv", ".ods"],
    "Presentations": [".ppt", ".pptx", ".odp"],
    "Archives":   [".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"],
    "Code":       [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c",
                   ".h", ".rb", ".go", ".rs", ".php", ".sh", ".bat", ".json",
                   ".xml", ".yaml", ".yml", ".toml", ".sql"],
    "Executables": [".exe", ".msi", ".dmg", ".deb", ".rpm", ".apk"],
    "Fonts":      [".ttf", ".otf", ".woff", ".woff2"],
}


def get_category(extension: str) -> str:
    """Return the category name for a given file extension."""
    ext = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def organize_directory(source_dir: str, dry_run: bool = False) -> dict:
    """
    Organize files in source_dir into categorized subfolders.

    Args:
        source_dir: Path to the directory to organize.
        dry_run:    If True, only simulate — don't actually move files.

    Returns:
        A summary dict with counts and file lists per category.
    """
    source_dir = os.path.abspath(source_dir)

    if not os.path.isdir(source_dir):
        raise NotADirectoryError(f"'{source_dir}' is not a valid directory.")

    summary = defaultdict(list)
    skipped = []
    errors = []

    entries = os.listdir(source_dir)
    files = [e for e in entries if os.path.isfile(os.path.join(source_dir, e))]

    if not files:
        print("⚠️  No files found to organize.")
        return {}

    print(f"\n{'[DRY RUN] ' if dry_run else ''}📂 Organizing: {source_dir}")
    print(f"   Found {len(files)} file(s)\n")

    for filename in files:
        # Skip this script itself and hidden files
        if filename.startswith(".") or filename == os.path.basename(__file__):
            skipped.append(filename)
            continue

        _, ext = os.path.splitext(filename)
        category = get_category(ext)

        src_path = os.path.join(source_dir, filename)
        dest_folder = os.path.join(source_dir, category)
        dest_path = os.path.join(dest_folder, filename)

        # Handle filename conflicts
        if os.path.exists(dest_path):
            name, extension = os.path.splitext(filename)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{name}_{timestamp}{extension}"
            dest_path = os.path.join(dest_folder, filename)

        try:
            if not dry_run:
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(src_path, dest_path)
            summary[category].append(filename)
            status = "→ (simulated)" if dry_run else "✔"
            print(f"  {status}  [{category}]  {filename}")
        except Exception as e:
            errors.append((filename, str(e)))
            print(f"  ✘  ERROR moving '{filename}': {e}")

    return dict(summary), skipped, errors


def generate_report(summary: dict, skipped: list, errors: list,
                    source_dir: str, dry_run: bool) -> str:
    """Build and return a plain-text report string."""
    lines = []
    lines.append("=" * 55)
    lines.append("       FILE ORGANISATION REPORT")
    lines.append(f"       {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}")
    lines.append("=" * 55)
    lines.append(f"  Directory : {source_dir}")
    lines.append(f"  Mode      : {'DRY RUN (no files moved)' if dry_run else 'LIVE'}")
    lines.append("-" * 55)

    total = 0
    for category, files in sorted(summary.items()):
        lines.append(f"\n  📁 {category} ({len(files)} file{'s' if len(files)>1 else ''})")
        for f in files:
            lines.append(f"      • {f}")
        total += len(files)

    lines.append("\n" + "-" * 55)
    lines.append(f"  Total moved : {total} file(s)")
    lines.append(f"  Skipped     : {len(skipped)} file(s)")
    lines.append(f"  Errors      : {len(errors)} file(s)")

    if skipped:
        lines.append(f"\n  Skipped files: {', '.join(skipped)}")
    if errors:
        lines.append("\n  Errors:")
        for fname, err in errors:
            lines.append(f"    • {fname}: {err}")

    lines.append("=" * 55)
    return "\n".join(lines)


def save_report(report: str, source_dir: str):
    """Save the report as a .txt file inside the source directory."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(source_dir, f"organisation_report_{timestamp}.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\n  📄 Report saved → {report_path}")


def main():
    # Parse arguments
    args = sys.argv[1:]
    dry_run = "--dry-run" in args
    dirs = [a for a in args if not a.startswith("--")]
    source_dir = dirs[0] if dirs else os.getcwd()

    print("\n🤖 File Management Automation Script")
    print("=" * 55)
    if dry_run:
        print("  ⚡ DRY RUN mode — no files will be moved.")

    try:
        summary, skipped, errors = organize_directory(source_dir, dry_run=dry_run)
    except NotADirectoryError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

    report = generate_report(summary, skipped, errors, source_dir, dry_run)
    print("\n" + report)

    if not dry_run and summary:
        save_report(report, source_dir)

    print("\n✅ Done!\n")


if __name__ == "__main__":
    main()
