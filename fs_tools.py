
import os
from pathlib import Path
from datetime import datetime
import pymupdf
from docx import Document


def read_file(filepath: str) -> dict:
    path = Path(filepath)

    try:
        if not path.exists():
            return {
                "success": False,
                "error": "File does not exist",
                "filepath": str(path)
            }

        if not path.is_file():
            return {
                "success": False,
                "error": "Path is not a file",
                "filepath": str(path)
            }

        extension = path.suffix.lower()
        content = ""

        if extension == ".txt":
            content = path.read_text(encoding="utf-8")

        elif extension == ".pdf":
            with pymupdf.open(path) as pdf:
                content = "\n".join(page.get_text() for page in pdf)

        elif extension == ".docx":
            document = Document(path)
            content = "\n".join(paragraph.text for paragraph in document.paragraphs)

        else:
            return {
                "success": False,
                "error": "Unsupported file format",
                "supported_formats": [".pdf", ".txt", ".docx"]
            }

        return {
            "success": True,
            "filepath": str(path.resolve()),
            "filename": path.name,
            "extension": extension,
            "size_bytes": path.stat().st_size,
            "modified_date": datetime.fromtimestamp(
                path.stat().st_mtime
            ).isoformat(),
            "content": content
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error),
            "filepath": str(path)
        }


def list_files(directory: str, extension: str = None) -> list:
    path = Path(directory)

    if not path.exists() or not path.is_dir():
        return []
    if extension:
        extension = extension.lower()
        if not extension.startswith("."):
            extension = "." + extension

    files = []

    try:
        for file in path.iterdir():
            if not file.is_file():
                continue

            if extension and file.suffix.lower() != extension.lower():
                continue

            stat = file.stat()

            files.append({
                "name": file.name,
                "filepath": str(file.resolve()),
                "extension": file.suffix.lower(),
                "size_bytes": stat.st_size,
                "modified_date": datetime.fromtimestamp(
                    stat.st_mtime
                ).isoformat()
            })

        return sorted(files, key=lambda item: item["name"].lower())

    except OSError:
        return []


def write_file(filepath: str, content: str) -> dict:
    path = Path(filepath)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        return {
            "success": True,
            "filepath": str(path.resolve()),
            "filename": path.name,
            "size_bytes": path.stat().st_size,
            "message": "File written successfully"
        }

    except Exception as error:
        return {
            "success": False,
            "filepath": str(path),
            "error": str(error)
        }


def search_in_file(filepath: str, keyword: str) -> dict:
    result = read_file(filepath)

    if not result["success"]:
        return result

    content = result["content"]
    matches = []
    keyword_lower = keyword.lower()

    if not keyword_lower:
        return {
            "success": False,
            "error": "Keyword cannot be empty"
        }

    search_position = 0

    while True:
        index = content.lower().find(keyword_lower, search_position)

        if index == -1:
            break

        start = max(0, index - 60)
        end = min(len(content), index + len(keyword) + 60)

        matches.append({
            "position": index,
            "context": content[start:end]
        })

        search_position = index + len(keyword)

    return {
        "success": True,
        "filepath": result["filepath"],
        "keyword": keyword,
        "match_count": len(matches),
        "matches": matches
    }

