# Student Record Management System
**Codomax Digital Solutions — Python Internship, Module 02**

A menu-driven Python application demonstrating CRUD operations (Create, Read, Update, Delete), functions, parameters, return values, lambda functions, list comprehensions, file handling, CSV/JSON storage, exception handling and debugging.

## Features
- Add, view, search, update and delete student records.
- Stores data in both `data/students.json` and `data/students.csv`.
- Validates required fields, age and email format.
- Handles file errors and invalid JSON.
- Uses only Python's standard library; no external packages needed.

## Files
- `main.py` — complete Student Record Management System.
- `concept_examples.py` — functions, lambda and list-comprehension and exception-handling examples.
- `data/students.csv` and `data/students.json` — data storage.
- `requirements.txt` — dependency note.

## Run
Install Python 3.10+, open a terminal in this folder and run:
```bash
python main.py
```
On some devices use `python3 main.py`.

## Sample test record
Student ID: STU101  
Name: Asha Kumar  
Age: 20  
Course: Computer Science  
Email: asha@example.com

Test all operations: add STU101, view records, search STU101, update the course, then delete STU101.

## Module 02 concepts
- **Functions:** separate functions handle each operation.
- **Parameters and return values:** validation and file functions receive data and return validated records/status.
- **Lambda:** `square = lambda number: number * number`.
- **List comprehension:** filters remaining records during deletion.
- **File handling:** `with open(...)` automatically closes files.
- **CSV/JSON:** records are saved in two structured file formats.
- **Exception handling:** `try/except/finally` handles invalid input and file/JSON errors.

## Virtual environment (optional)
Create one with:
```bash
python -m venv .venv
```
Activate:
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

No packages need installing for this project.

## Debugging checklist
1. Read the error message and note the line number.
2. Check indentation, brackets, quotes and spelling.
3. Confirm the terminal is opened in the project folder.
4. Check that the `data` folder is writable.
5. Test one menu operation at a time with sample data.
6. Ensure manually edited JSON uses double quotes and valid commas.

Prepared as a learning project for the Codomax Digital Solutions Python Programming Internship.
