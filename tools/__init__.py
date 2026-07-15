"""
Shared tools available to all agents in the software engineering team.
"""

import json
import os
from pathlib import Path
from typing import Any


# ─── File System Tools ────────────────────────────────────────────────

def read_file(
    path: str,
    offset: int = 0,
    limit: int | None = None,
    encoding: str = "utf-8",
    **kwargs: Any,
) -> str:
    """Read the contents of a file, optionally with line offset and limit.

    Args:
        path: Relative or absolute path to the file.
        offset: Line number to start reading from (0-based, default: 0).
        limit: Maximum number of lines to return (default: all).
        encoding: File encoding (default: utf-8).

    Returns:
        File contents as string.
    """
    p = Path(path)
    if not p.exists():
        return f"❌ File not found: {path}"
    lines = p.read_text(encoding=encoding).splitlines()
    if offset > 0:
        lines = lines[offset:]
    if limit is not None:
        lines = lines[:limit]
    return "\n".join(lines)


def write_file(path: str, content: str, encoding: str = "utf-8") -> str:
    """Write content to a file, creating directories if needed.

    Args:
        path: Relative or absolute path to the file.
        content: Content to write.
        encoding: File encoding (default: utf-8).

    Returns:
        Confirmation message.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding=encoding)
    return f"✅ Written {len(content)} chars to: {path}"


def list_directory(path: str = ".") -> str:
    """List files and directories at the given path.

    Args:
        path: Directory path (default: current directory).

    Returns:
        Formatted directory listing.
    """
    p = Path(path)
    if not p.exists():
        return f"❌ Directory not found: {path}"
    items = []
    for item in sorted(p.iterdir()):
        prefix = "📁" if item.is_dir() else "📄"
        items.append(f"  {prefix} {item.name}")
    return "\n".join(items) if items else "(empty)"


# ─── Code Analysis Tools ──────────────────────────────────────────────

def count_lines_of_code(path: str) -> str:
    """Count lines of code in a file or directory.

    Args:
        path: File or directory path.

    Returns:
        LOC summary.
    """
    p = Path(path)
    if p.is_file():
        lines = len(p.read_text(encoding="utf-8", errors="ignore").splitlines())
        return f"📄 {p.name}: {lines} lines"
    if p.is_dir():
        total = 0
        files = 0
        for ext in ["*.py", "*.js", "*.ts", "*.go", "*.rs", "*.java", "*.cs"]:
            for f in p.rglob(ext):
                total += len(f.read_text(encoding="utf-8", errors="ignore").splitlines())
                files += 1
        return f"📁 {p.name}: {total} lines across {files} files"
    return f"❌ Path not found: {path}"


def search_code(pattern: str, path: str = ".", file_types: str = "*.py") -> str:
    """Search for a pattern in code files.

    Args:
        pattern: Text or regex pattern to search for.
        path: Directory to search in.
        file_types: Glob pattern for file types.

    Returns:
        Search results with file paths and line numbers.
    """
    import re

    p = Path(path)
    results = []
    try:
        regex = re.compile(pattern, re.IGNORECASE)
        for f in p.rglob(file_types):
            for i, line in enumerate(
                f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
            ):
                if regex.search(line):
                    results.append(f"  {f}:{i} | {line.strip()[:100]}")
    except re.error:
        return f"❌ Invalid regex pattern: {pattern}"

    if not results:
        return f"🔍 No matches found for '{pattern}'"
    return "\n".join(results[:50])  # Limit to 50 results


# ─── Testing Tools ────────────────────────────────────────────────────

def run_tests(test_path: str = "tests") -> str:
    """Run the project's test suite.

    Args:
        test_path: Path to test directory or file.

    Returns:
        Test execution output.
    """
    import subprocess
    import sys

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", test_path, "-v", "--tb=short"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        return result.stdout[-3000:] if len(result.stdout) > 3000 else result.stdout
    except FileNotFoundError:
        return "⚠️ pytest not installed. Run: pip install pytest"
    except subprocess.TimeoutExpired:
        return "⏱️ Test execution timed out (120s)"


# ─── Project Analysis ─────────────────────────────────────────────────

def analyze_project_structure(path: str = ".") -> str:
    """Analyze the project structure and provide a summary.

    Args:
        path: Project root path.

    Returns:
        Project structure analysis.
    """
    p = Path(path)
    if not p.exists():
        return f"❌ Path not found: {path}"

    summary = {
        "root": str(p.absolute()),
        "files": 0,
        "directories": 0,
        "file_types": {},
        "has_tests": False,
        "has_docs": False,
        "has_config": False,
    }

    for item in p.rglob("*"):
        if item.is_file():
            summary["files"] += 1
            ext = item.suffix or "no-ext"
            summary["file_types"][ext] = summary["file_types"].get(ext, 0) + 1
        elif item.is_dir():
            summary["directories"] += 1
            if "test" in item.name.lower():
                summary["has_tests"] = True
            if "doc" in item.name.lower():
                summary["has_docs"] = True
            if "config" in item.name.lower():
                summary["has_config"] = True

    lines = [
        f"📊 Project Analysis: {summary['root']}",
        f"   Files: {summary['files']} | Directories: {summary['directories']}",
        f"   File types: {dict(sorted(summary['file_types'].items(), key=lambda x: -x[1]))}",
        f"   Tests: {'✅' if summary['has_tests'] else '❌'} | "
        f"Docs: {'✅' if summary['has_docs'] else '❌'} | "
        f"Config: {'✅' if summary['has_config'] else '❌'}",
    ]
    return "\n".join(lines)


# ─── Tool Registry ────────────────────────────────────────────────────

from agent_framework import FunctionTool

TOOL_DEFINITIONS = [
    FunctionTool(
        name="read_file",
        description="Read the contents of a file. Use this to examine source code, config files, or documentation.",
        func=read_file,
        input_model={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Relative or absolute path to the file",
                },
                "offset": {
                    "type": "integer",
                    "description": "Line number to start reading from (0-based, default: 0)",
                    "default": 0,
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of lines to return (default: all)",
                },
                "encoding": {
                    "type": "string",
                    "description": "File encoding, default utf-8",
                    "default": "utf-8",
                },
            },
            "required": ["path"],
        },
    ),
    FunctionTool(
        name="write_file",
        description="Write content to a file, creating parent directories if they don't exist.",
        func=write_file,
        input_model={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path where the file should be written",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file",
                },
            },
            "required": ["path", "content"],
        },
    ),
    FunctionTool(
        name="list_directory",
        description="List files and directories at a given path.",
        func=list_directory,
        input_model={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Directory path, defaults to current directory",
                    "default": ".",
                },
            },
            "required": [],
        },
    ),
    FunctionTool(
        name="search_code",
        description="Search for a pattern in code files using regex.",
        func=search_code,
        input_model={
            "type": "object",
            "properties": {
                "pattern": {
                    "type": "string",
                    "description": "Text or regex pattern to search for",
                },
                "path": {
                    "type": "string",
                    "description": "Directory to search in",
                    "default": ".",
                },
                "file_types": {
                    "type": "string",
                    "description": "Glob pattern for file types, e.g. '*.py'",
                    "default": "*.py",
                },
            },
            "required": ["pattern"],
        },
    ),
    FunctionTool(
        name="run_tests",
        description="Run the project's test suite using pytest.",
        func=run_tests,
        input_model={
            "type": "object",
            "properties": {
                "test_path": {
                    "type": "string",
                    "description": "Path to test directory or file",
                    "default": "tests",
                },
            },
            "required": [],
        },
    ),
    FunctionTool(
        name="analyze_project_structure",
        description="Analyze the project structure and provide a summary of files, types, and key features.",
        func=analyze_project_structure,
        input_model={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Project root path",
                    "default": ".",
                },
            },
            "required": [],
        },
    ),
    FunctionTool(
        name="count_lines_of_code",
        description="Count lines of code in a file or directory.",
        func=count_lines_of_code,
        input_model={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "File or directory path to count",
                },
            },
            "required": ["path"],
        },
    ),
]

# Map function names to implementations (kept for backward compatibility)
TOOL_HANDLERS: dict[str, callable] = {  # type: ignore[type-arg]
    "read_file": read_file,
    "write_file": write_file,
    "list_directory": list_directory,
    "search_code": search_code,
    "run_tests": run_tests,
    "analyze_project_structure": analyze_project_structure,
    "count_lines_of_code": count_lines_of_code,
}
