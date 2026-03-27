"""Small data structures for organizer inputs and outputs."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class FileCategory:
    """Represents a file category and the extensions that belong to it."""

    folder_name: str
    extensions: set[str]


@dataclass(frozen=True)
class FileMove:
    """Represents one file move from its original path to its final destination."""

    source_name: str
    destination_folder: str
    destination_name: str


@dataclass
class OrganizeResult:
    """Represents the outcome of organizing a directory."""

    target_directory: Path
    dry_run: bool = False
    moved_files: list[FileMove] = field(default_factory=list)
    skipped_files: list[str] = field(default_factory=list)
    created_folders: list[str] = field(default_factory=list)

    @property
    def moved_count(self) -> int:
        """Return the number of files that were organized."""
        return len(self.moved_files)

    @property
    def skipped_count(self) -> int:
        """Return the number of files that were skipped."""
        return len(self.skipped_files)
