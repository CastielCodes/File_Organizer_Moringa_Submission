"""Core workflow for scanning a directory and organizing files."""

from __future__ import annotations

from pathlib import Path

from organizer.models.organize_result import FileMove, OrganizeResult
from organizer.rules.categories import get_category_for_file
from organizer.utils.file_helpers import ensure_directory, is_regular_file, move_file_safely


def organize_directory(target_directory: Path, dry_run: bool = False) -> OrganizeResult:
    """Organize files in the given directory into category folders."""
    if not target_directory.exists():
        raise FileNotFoundError(f"Directory not found: {target_directory}")

    if not target_directory.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {target_directory}")

    result = OrganizeResult(target_directory=target_directory, dry_run=dry_run)

    for item in sorted(target_directory.iterdir(), key=lambda path: path.name.lower()):
        if not is_regular_file(item):
            continue

        category = get_category_for_file(item)
        if category is None:
            result.skipped_files.append(item.name)
            continue

        destination_folder = target_directory / category.folder_name
        destination_file = destination_folder / item.name

        if dry_run:
            result.moved_files.append(
                FileMove(
                    source_name=item.name,
                    destination_folder=category.folder_name,
                    destination_name=item.name,
                )
            )
            continue

        if category.folder_name not in result.created_folders and not destination_folder.exists():
            result.created_folders.append(category.folder_name)

        ensure_directory(destination_folder)
        final_path = move_file_safely(item, destination_file)
        result.moved_files.append(
            FileMove(
                source_name=item.name,
                destination_folder=final_path.parent.name,
                destination_name=final_path.name,
            )
        )

    return result
