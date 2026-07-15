"""
Tests for the shared tools module.
"""

import tempfile
from pathlib import Path

from tools import (
    analyze_project_structure,
    count_lines_of_code,
    list_directory,
    read_file,
    search_code,
    write_file,
)


class TestFileTools:
    """Test file I/O tools."""

    def test_write_and_read_file(self):
        """Test writing and reading back a file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "test.txt"
            content = "Hello, World!\nThis is a test."

            result = write_file(str(filepath), content)
            assert "Written" in result
            assert filepath.exists()

            read_back = read_file(str(filepath))
            assert read_back == content

    def test_read_nonexistent_file(self):
        """Test reading a file that doesn't exist."""
        result = read_file("/nonexistent/path/file.txt")
        assert "not found" in result.lower() or "❌" in result

    def test_list_directory(self):
        """Test directory listing."""
        result = list_directory(".")
        assert result  # Should have some content
        assert isinstance(result, str)

    def test_list_nonexistent_directory(self):
        """Test listing a directory that doesn't exist."""
        result = list_directory("/nonexistent/path")
        assert "not found" in result.lower() or "❌" in result

    def test_write_creates_directories(self):
        """Test that write_file creates parent directories."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "sub" / "deep" / "test.txt"
            write_file(str(filepath), "nested file")
            assert filepath.exists()


class TestCodeAnalysisTools:
    """Test code analysis utilities."""

    def test_count_lines_in_file(self):
        """Test counting lines in a single file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "app.py"
            filepath.write_text("line1\nline2\nline3\n")
            result = count_lines_of_code(str(filepath))
            assert "3 lines" in result

    def test_count_lines_in_directory(self):
        """Test counting lines in a directory."""
        with tempfile.TemporaryDirectory() as tmpdir:
            (Path(tmpdir) / "a.py").write_text("x\n" * 5)
            (Path(tmpdir) / "b.py").write_text("y\n" * 10)
            result = count_lines_of_code(str(tmpdir))
            assert "15 lines" in result

    def test_search_code_found(self):
        """Test searching for a pattern that exists."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "code.py"
            filepath.write_text("def hello_world():\n    return 'hi'\n")
            result = search_code("hello_world", str(tmpdir))
            assert "hello_world" in result

    def test_search_code_not_found(self):
        """Test searching for a pattern that doesn't exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "code.py"
            filepath.write_text("def foo():\n    pass\n")
            result = search_code("xyzzy_nonexistent", str(tmpdir))
            assert "No matches" in result

    def test_search_invalid_regex(self):
        """Test searching with an invalid regex pattern."""
        result = search_code("[invalid", ".")
        assert "Invalid regex" in result


class TestProjectAnalysis:
    """Test project structure analysis."""

    def test_analyze_current_directory(self):
        """Test analyzing the current project."""
        result = analyze_project_structure(".")
        assert "Project Analysis" in result
        assert "Files:" in result
        assert "Directories:" in result

    def test_analyze_nonexistent_path(self):
        """Test analyzing a nonexistent path."""
        result = analyze_project_structure("/nonexistent")
        assert "not found" in result.lower() or "❌" in result
