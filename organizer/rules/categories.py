"""Category rules based on file extensions."""

from __future__ import annotations

from pathlib import Path

from organizer.models.organize_result import FileCategory


CATEGORIES = [
    FileCategory("Images", {".jpg", ".jpeg", ".png", ".gif", ".webp"}),
    FileCategory("Documents", {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"}),
    FileCategory("Videos", {".mp4", ".mov", ".mkv", ".avi"}),
    FileCategory("Audio", {".mp3", ".wav", ".aac", ".flac"}),
    FileCategory("Archives", {".zip", ".rar", ".7z", ".tar", ".gz"}),
    FileCategory("Code", {".py", ".js", ".html", ".css", ".json"}),
]


def get_category_for_file(file_path: Path) -> FileCategory | None:
    """Return the matching category for a file, or None if unsupported."""
    suffix = file_path.suffix.lower()

    for category in CATEGORIES:
        if suffix in category.extensions:
            return category

    return None


def get_supported_extensions() -> list[str]:
    """Return a sorted list of all supported file extensions."""
    extensions: set[str] = set()

    for category in CATEGORIES:
        extensions.update(category.extensions)

    return sorted(extensions)
