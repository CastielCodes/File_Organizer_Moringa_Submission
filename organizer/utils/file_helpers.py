"""Helpers for safe directory creation and file moves."""

from __future__ import annotations

from pathlib import Path


def ensure_directory(directory: Path) -> None:
    """Create the directory if it does not already exist."""
    directory.mkdir(parents=True, exist_ok=True)


def resolve_target_directory(path_text: str) -> Path:
    """Convert user input into an absolute path."""
    return Path(path_text).expanduser().resolve()


def is_regular_file(path: Path) -> bool:
    """Return True when a path points to a normal file."""
    return path.is_file()


def move_file_safely(source: Path, destination: Path) -> Path:
    """Move a file and avoid overwriting an existing file with the same name."""
    candidate = destination
    counter = 1

    while candidate.exists():
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        counter += 1

    return source.rename(candidate)
