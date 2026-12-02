# Resume File Assistant

An LLM-powered file assistant that allows users to manage, read, search, and analyze candidate resumes using natural-language instructions.

The application uses a locally running LLM through Ollama to understand user requests and invoke Python file-system tools.

## Features

- Read PDF, TXT, and DOCX files.
- List files in a directory with optional extension filtering.
- Write files and automatically create missing directories.
- Search for keywords inside individual resume files.
- Search across all resumes and identify matching candidates.
- Extract candidate names and technical skills.
- Generate keyword-based candidate reports.
- Interact with the assistant using natural language.
- Run the LLM locally through Ollama.

## Technologies Used

- Python
- Ollama
- Llama 3.1 (8B)
- PyMuPDF
- python-docx

## Project Structure

```text
ResumeFileAssistant/
│
├── fs_tools.py
├── llm_file_assistant.py
├── generate_resumes.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── resumes/
│   ├── candidate_1.txt
│   ├── candidate_2.txt
│   ├── candidate_3.docx
│   ├── candidate_4.docx
│   ├── candidate_5.pdf
│   ├── candidate_6.pdf
│   ├── john_doe.txt
│   └── sarah_smith.txt
│
├── output/
│   ├── python_candidates.txt
│   └── java_candidates.txt
│
└── tests/
    └── test_fs_tools.py


## Prerequisites

- Python 3.10 or later
- Ollama installed and running
- Llama 3.1 (8B) model

## Installation

1. Clone or download this repository.
2. Navigate to the project directory:

   ```bash
   cd ResumeFileAssistant
   ```

3. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Download the required Ollama model:

   ```bash
   ollama pull llama3.1:8b
   ```

## Running the Application

Ensure Ollama is running, then execute:

```bash
python llm_file_assistant.py
```

Enter natural-language instructions to list, read, search, and analyze resumes or generate candidate reports.

Type `exit` to close the assistant.

## Running Tests

Execute the following command:

```bash
python -m unittest discover -s tests -v
```

## Sample Operations

- List all resumes in the resumes directory.
- List resumes with a specific extension.
- Read and summarize a candidate's resume.
- Search for a keyword in an individual resume.
- Find all candidates with a particular technical skill.
- Generate a report containing matching candidates.

## Implementation Notes

The application uses Ollama with Llama 3.1 (8B) for natural-language understanding and tool selection. Python functions perform the actual file operations and resume analysis. Resume files can be in PDF, DOCX, or TXT format.

