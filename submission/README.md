# MORINGA AI CAPSTONE PROJECT

## Beginner's Toolkit with GenAI

### Smart File Organizer CLI with Python

**Submitted By:** Noanne Ndombi  
**Program:** Moringa AI Access Program - Cohort 9  
**Submitted To:** Jerald Nyaga  
**Date:** March 27, 2026  
**Institution:** Moringa School

## Submission Files

This folder contains the submission-ready version of my capstone documentation.

- Markdown version: `submission/README.md`
- Original Word document: `submission/original/MORINGA AI CAPSTONE PROJECT - Noanne.docx`
- Extracted screenshots and images: `submission/assets/`

---

## 1. Title & Objective

**Project Title:**  
Smart File Organizer CLI with Python

**Technology Chosen:**  
I chose Python to build this project.

**Why I Chose It:**  
As a junior developer, Python was a good choice because it has simple syntax, reads almost like plain English, and is widely used for automation. This made it easier for me to focus on learning programming logic without getting overwhelmed by complicated language rules.

**End Goal of the Project:**  
The goal of this project is to build a beginner-friendly command-line tool that scans a folder, identifies files by extension, creates category folders such as Images, Documents, and Videos, and moves files into the correct location automatically.

The bigger learning goal was to understand how to structure a real Python project, separate concerns across modules, and build something practical that solves a real problem.

## 2. Quick Summary of the Technology

**What is Python in this context?**  
In this project, Python is the programming language used to create an automation script that works from the command line. It helps me read files, inspect directories, organize data, and move files safely.

**Where is Python commonly used?**  
Python is commonly used for:

- automation scripts
- web development
- data analysis
- machine learning
- testing
- system administration

**Real-world example related to automation or file handling:**  
A real-world example is automatically organizing a Downloads folder by moving PDFs into Documents, images into Images, and ZIP files into Archives. This saves time and keeps folders clean without doing everything manually.

## 3. System Requirements

**OS Compatibility:**

- Windows
- macOS
- Linux

This project was developed and tested in a Windows-style environment, so the examples use Windows paths.

**Tools/Editors Used:**

- Python
- VS Code
- Terminal / PowerShell
- Git for version control
- Codex as an AI development assistant

**Required Packages:**  
This project currently uses Python standard library modules only, so no external pip package is required for the main script.

Main standard library modules used:

- `argparse`
- `pathlib`
- `dataclasses`

Optional for testing:

- `pytest`

## 4. Installation & Setup Instructions

### Step 1: Make sure Python is installed

Check your Python version:

```bash
python --version
```

### Step 2: Open the project folder in VS Code

```bash
code "D:\WEB PROJECTS\Moinga AI Capstone"
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

On Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

On Command Prompt:

```bash
.venv\Scripts\activate
```

### Step 5: Run the project

To organize a folder:

```bash
python main.py "C:\Users\NOANNE\Desktop\CLI Test Folder"
```

To preview changes without moving files:

```bash
python main.py "C:\Users\NOANNE\Desktop\CLI Test Folder" --dry-run
```

To see supported file types:

```bash
python main.py --show-types
```

### Step 6: Run tests later if needed

If `pytest` is installed:

```bash
pytest
```

## 5. Minimal Working Example

**What the Script Does:**  
This script scans a target directory, checks each file's extension, matches it to a category, creates a folder for that category if needed, and moves the file there. If a file type is not supported, it is skipped. If a file with the same name already exists, the script avoids overwriting it.

**Simple Example Based on the Project:**

```python
from pathlib import Path
from organizer.services.file_organizer import organize_directory

# Choose the folder you want to organize
target_folder = Path(r"C:\Users\NOANNE\Desktop\CLI Test Folder")

# Run the organizer
result = organize_directory(target_folder, dry_run=True)

# Show what would happen
print(f"Moved: {result.moved_count}")
print(f"Skipped: {result.skipped_count}")

for move in result.moved_files:
    print(f"{move.source_name} -> {move.destination_folder}\\{move.destination_name}")
```

**What This Example Does:**

- imports the organizing logic
- points to a target folder
- runs the organizer in dry-run mode
- prints a summary of files that would be moved

**Expected Output Example:**

```text
Moved: 2
Skipped: 1
photo.jpg -> Images\photo.jpg
notes.txt -> Documents\notes.txt
```

## 6. AI Prompt Journal

This project was built step by step with AI support, and the prompts reflected both development tasks and learning goals.

**Example prompts I used:**

- "Analyze the structure of my project and explain its purpose in your own words."
- "Please design an improved file and folder structure for this project."
- "Generate boilerplate code for this structure."
- "Help me complete the implementation across all modules."
- "Explain why my CLI command fails when the folder path contains spaces."
- "Help me document the project in a clear beginner-friendly way."

**What the AI helped me achieve:**

- understand the current codebase
- improve the project structure
- split responsibilities into modules
- generate starter code
- complete the implementation
- fix a real CLI usage issue
- write clearer documentation
- learn Python concepts while building

**Evaluation of how helpful the AI was:**  
The AI was very helpful as a development partner because it did not just generate code. It also explained why the structure mattered, how the CLI flow worked, and what beginner-friendly Python concepts were being used. That made the project feel like both a coding task and a learning exercise.

The most useful part was that it helped translate confusing errors and abstract project structure ideas into practical next steps I could understand.

## 7. Common Issues & Fixes

### Issue 1: CLI argument error with spaces in the folder path

**Error:**

```text
main.py: error: unrecognized arguments: Test Folder
```

**Cause:**  
The command was written without quotes around a path containing spaces:

```bash
python main.py C:\Users\NOANNE\Desktop\CLI Test Folder
```

The terminal split that into multiple arguments:

- `C:\Users\NOANNE\Desktop\CLI`
- `Test`
- `Folder`

But the script expected one directory argument, not three.

**Fix:**  
Wrap the whole path in quotes:

```bash
python main.py "C:\Users\NOANNE\Desktop\CLI Test Folder"
```

**What I Learned:**  
In CLI programs, spaces separate arguments. Quotes tell the terminal to treat the whole path as one value.

### Issue 2: Understanding how to structure a Python project

**Cause:**  
At first, the project had only a small number of files, so everything could easily become mixed together.

**Fix:**  
The project was refactored into:

- `cli.py` for command-line handling
- `services/` for organizing logic
- `rules/` for extension mappings
- `utils/` for helpers
- `models/` for simple data structures

**What I Learned:**  
A better structure makes the code easier to read, test, and grow over time.

### Issue 3: Preventing file overwrite problems

**Cause:**  
If two files with the same name already existed in the destination folder, one could overwrite the other.

**Fix:**  
The helper function adds a number to the filename when needed, such as:

- `photo.jpg`
- `photo_1.jpg`

**What I Learned:**  
Safety features matter even in small automation projects.

## 8. References

**Official Python Documentation**

- Python documentation: <https://docs.python.org/3/>
- argparse: <https://docs.python.org/3/library/argparse.html>
- pathlib: <https://docs.python.org/3/library/pathlib.html>
- dataclasses: <https://docs.python.org/3/library/dataclasses.html>

**Beginner-Friendly Learning Resources**

- Python Tutorial: <https://docs.python.org/3/tutorial/>
- Automate the Boring Stuff with Python: <https://automatetheboringstuff.com/>
- Real Python: <https://realpython.com/>

**Why These References Matter for My Project**

- `argparse` helped me build the command-line interface
- `pathlib` helped me work with files and folders cleanly
- `dataclasses` helped me organize result data clearly
- beginner tutorials helped connect theory to the practical automation task I built

This project reflects my learning journey as a junior developer: starting with a simple idea, improving the folder structure, building the CLI step by step, solving real mistakes, and ending with a working automation tool that feels much closer to a real software project than a single script.

---

## Learning Journey Documented

### Step 1. Launched IDE - VS Code

I began by opening my project in VS Code so I could work in a clean Python development environment.

### Step 2. Created README

I created a README file to describe the purpose of the project and keep the scope visible from the start.

### Step 3. Added TODO to track tasks

I created a TODO file to keep track of setup, implementation, testing, and submission tasks.

### Step 4. Opened terminal to confirm Python version

I used the terminal to confirm that Python was installed and available before building the CLI tool.

![Python version check screenshot](assets/image6.png)

### Step 5. Followed best practices for the language

I started thinking about Python best practices early in the project, especially:

- separating major functionality into different files
- commenting files clearly
- keeping the project readable as a beginner

### Step 6. Installed Codex as my code assistant

I connected Codex to the project to help me reason through structure, implementation, debugging, and documentation.

![Codex installation / setup screenshot](assets/image5.png)

### Step 7. Tested what Codex understood about my project

After installation, I wanted to test and see what Codex knew about my project before I continued using it. My goal was to determine its capabilities as a code assistant.

**Prompt 1**

> I've just installed you and connected you to my project. Before I proceed, I want to evaluate how well you understand my codebase and how effectively you can assist me as a development partner.
> 
> Please do the following:
> Analyze the structure of my project and explain its purpose in your own words.
> Read through the comments and README files in the project and summarize the intent, documentation quality, and any gaps or inconsistencies between the documentation and the actual code.

**Response Summary**

The response correctly identified that the project was still at an early scaffold stage. It recognized the purpose of the tool, described the initial files, and pointed out that the documentation described more than the code had actually implemented at that point.

### Step 8. Asked Codex to design a better project structure

At this stage, I wanted help designing a Python structure that was simple enough for a beginner but still realistic and scalable.

**Prompt 2**

> I'm building a beginner-friendly Python CLI project for organizing files in a directory based on file extensions (and possibly filename patterns).
> 
> This is my current project state:
> I have a README.md describing the idea at a high level
> main.py is the intended CLI entry point
> organizer.py is meant to contain the file-sorting logic
> A TODO file outlines setup, implementation, and testing steps
> The project currently has no real logic yet - only comments and structure
> I am a junior developer learning Python, so I want a structure that is simple, clear, and scalable as I grow.
> Please design an improved file and folder structure for this project.

This helped me move from a single-script idea toward a more maintainable package layout.

### Step 9. Asked for boilerplate code in the new structure

Once the folders were decided, I asked Codex to redistribute responsibilities and generate beginner-friendly starter code.

**Prompt 3**

> I've decided to use the following project structure for my Python file-organizing CLI tool:
> 
> organizer/
> +-- cli.py
> +-- services/
> +-- rules/
> +-- utils/
> +-- models/
> 
> This project is a beginner-friendly automation tool that organizes files in a directory based on file extensions (and possibly filename patterns).
> I am a junior developer learning Python, so I need both working code and clear explanations.
> Please help me generate boilerplate code for this structure and explain how the files connect.

This stage helped me understand package structure, imports, and how a CLI hands control to the service layer.

### Step 10. Asked Codex to complete the project implementation

I then asked Codex to help complete the actual working version of the project.

The request focused on:

- scanning a target directory
- identifying files by extension
- creating category folders
- moving files safely
- keeping the project beginner-friendly
- explaining the code clearly

This stage turned the project from structure and boilerplate into a working automation tool.

### Step 11. Debugged a real CLI error

When I first ran the script using a folder path with spaces, I got an argument parsing error.

**Error received**

![CLI error screenshot](assets/image3.png)

**Prompt 4**

> I tried running my script using the command:
> python main.py C:\Users\NOANNE\Desktop\CLI Test Folder
> 
> and I got the following error:
> usage: main.py [-h] [--dry-run] [--show-types] [target_directory]
> main.py: error: unrecognized arguments: Test Folder
> 
> Please help me understand this error clearly.

**Solution**

The correct way to pass a path with spaces is to wrap the whole path in quotes.

```bash
python main.py "C:\Users\NOANNE\Desktop\CLI Test Folder"
```

Here is the screenshot of the successful run after fixing the command:

![Successful CLI run screenshot](assets/image1.png)

### Step 12. Before and after organizing the folder

**Before organized folder**

![Before organizing folder screenshot](assets/image2.png)

**Now organized folder**

![After organizing folder screenshot](assets/image4.png)

---

## Reflection

This submission captures both the technical outcome and the learning process behind it. I did not only build a Python CLI tool; I also learned how to:

- break a problem into smaller modules
- use Python packages and imports more confidently
- debug argument parsing errors
- protect files from being overwritten
- document my work clearly
- use AI as a practical development partner

The project started as a simple idea and became a complete beginner-friendly automation tool with a documented learning journey.
