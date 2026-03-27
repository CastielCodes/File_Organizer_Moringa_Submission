"""Command-line interface for the file organizer."""

from __future__ import annotations

import argparse
import sys

from organizer.rules.categories import get_supported_extensions
from organizer.services.file_organizer import organize_directory
from organizer.utils.file_helpers import resolve_target_directory


def build_parser() -> argparse.ArgumentParser:
    """Create and return the CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Organize files in a directory based on file extensions."
    )
    parser.add_argument(
        "target_directory",
        nargs="?",
        default=".",
        help="Directory to organize. Defaults to the current folder.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would happen without moving any files.",
    )
    parser.add_argument(
        "--show-types",
        action="store_true",
        help="Print the supported file extensions and exit.",
    )
    return parser


def print_supported_extensions() -> None:
    """Print the list of file extensions supported by the organizer."""
    print("Supported file types:")
    for extension in get_supported_extensions():
        print(f"- {extension}")


def main() -> int:
    """Parse arguments, run the organizer, and print the result."""
    parser = build_parser()
    args = parser.parse_args()

    if args.show_types:
        print_supported_extensions()
        return 0

    target_directory = resolve_target_directory(args.target_directory)

    try:
        result = organize_directory(target_directory, dry_run=args.dry_run)
    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Target directory: {result.target_directory}")
    print(f"Mode: {'dry run' if result.dry_run else 'live run'}")

    if result.moved_files:
        print("\nFiles organized:")
        for move in result.moved_files:
            print(
                f"- {move.source_name} -> {move.destination_folder}\\{move.destination_name}"
            )
    else:
        print("\nNo files were moved.")

    if result.created_folders and not result.dry_run:
        print("\nFolders created:")
        for folder_name in result.created_folders:
            print(f"- {folder_name}")

    if result.skipped_files:
        print("\nSkipped files:")
        for file_name in result.skipped_files:
            print(f"- {file_name}")

    print(
        f"\nSummary: moved {result.moved_count} file(s), "
        f"skipped {result.skipped_count} file(s)."
    )
    return 0
