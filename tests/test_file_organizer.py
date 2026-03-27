"""Basic tests for the organizer service."""

from pathlib import Path

from organizer.services.file_organizer import organize_directory


def test_organize_directory_dry_run(tmp_path: Path) -> None:
    """A dry run should report supported files without moving them."""
    sample_file = tmp_path / "photo.jpg"
    sample_file.write_text("image content", encoding="utf-8")

    result = organize_directory(tmp_path, dry_run=True)

    assert result.moved_files[0].source_name == "photo.jpg"
    assert result.moved_files[0].destination_folder == "Images"
    assert sample_file.exists()



def test_organize_directory_moves_supported_files(tmp_path: Path) -> None:
    """A live run should move files into the correct category folder."""
    sample_file = tmp_path / "notes.txt"
    sample_file.write_text("study notes", encoding="utf-8")

    result = organize_directory(tmp_path)

    moved_file = tmp_path / "Documents" / "notes.txt"
    assert result.moved_count == 1
    assert moved_file.exists()
    assert not sample_file.exists()



def test_organize_directory_skips_unknown_files(tmp_path: Path) -> None:
    """Files with unknown extensions should remain in place."""
    sample_file = tmp_path / "data.xyz"
    sample_file.write_text("unknown type", encoding="utf-8")

    result = organize_directory(tmp_path)

    assert result.skipped_files == ["data.xyz"]
    assert sample_file.exists()
