File Organizer (Learning Python for Beginners)

Submission Note
A submission-ready version of the capstone report is available in `submission/README.md`, together with the original Word document and embedded screenshots.

Description
This project is a beginner-friendly Python command-line tool that organizes files in a directory into folders such as Images, Documents, Videos, Audio, Archives, and Code.

Project Structure
- `main.py` starts the application.
- `organizer/cli.py` reads command-line arguments and prints user-friendly output.
- `organizer/services/` contains the organizing workflow.
- `organizer/rules/` stores file-category rules.
- `organizer/utils/` contains helper functions for file and folder handling.
- `organizer/models/` stores small data structures used by the app.
- `tests/` contains basic tests for the organizer service.

How To Run
```bash
python main.py "C:\path\to\target-folder"
```

Optional flags
- `--dry-run` shows what would happen without moving files.
- `--show-types` prints the supported file extensions.

Example Commands
```bash
python main.py "C:\Users\YourName\Downloads"
python main.py "C:\Users\YourName\Downloads" --dry-run
python main.py --show-types
```

Expected Input
- A path to the directory you want to organize.
- Optional flags such as `--dry-run`.

Expected Output
- The program prints the target directory.
- It tells you whether the run is a dry run or a live run.
- It lists files that were organized.
- It lists any folders that were created.
- It lists unsupported files that were skipped.
- It prints a short summary at the end.

Current Behavior
- Files are grouped by extension.
- Supported categories include Images, Documents, Videos, Audio, Archives, and Code.
- Unknown file types stay where they are.
- Existing files are never overwritten. If a name already exists, a number is added.
