from pathlib import Path
import json
import re
import ollama

from fs_tools import read_file, list_files, write_file, search_in_file

MODEL = "llama3.1:8b"
def search_all_resumes(keyword: str) -> dict:
    """Search every resume and return candidates with matching keywords."""

    files = list_files("resumes")
    results = []

    for file_info in files:
        filepath = file_info["filepath"]
        file_result = read_file(filepath)

        if not file_result.get("success"):
            continue

        content = file_result["content"]

        # Match complete words, so Java does not match JavaScript.
        pattern = rf"(?<!\w){re.escape(keyword)}(?!\w)"
        matches = re.findall(pattern, content, flags=re.IGNORECASE)

        if not matches:
            continue

        content_lines = content.splitlines()
        name = next(
            (line.strip() for line in content_lines if line.strip()),
            file_info["name"]
        )

        skills = "Not specified"

        for index, line in enumerate(content_lines):
            if "TECHNICAL SKILLS" in line.upper():
                if ":" in line:
                    skills = line.split(":", 1)[1].strip()
                else:
                    for next_line in content_lines[index + 1:]:
                        if next_line.strip():
                            skills = next_line.strip()
                            break
                break

        results.append({
            "candidate_name": name,
            "filename": file_info["name"],
            "skills": skills,
            "match_count": len(matches)
        })

    return {
        "success": True,
        "files_checked": len(files),
        "matching_candidates": len(results),
        "results": results
    }


def create_keyword_report(keyword: str, output_filename: str) -> dict:
    """Create a report of candidates whose resumes contain a keyword."""
    result = search_all_resumes(keyword)

    if not result["success"]:
        return result

    lines = [
        f"Candidates whose resumes mention: {keyword}",
        "=" * 45,
        f"Resumes checked: {result['files_checked']}",
        f"Matching candidates: {result['matching_candidates']}",
        ""
    ]

    for candidate in result["results"]:
        lines.extend([
            f"Name: {candidate['candidate_name']}",
            f"Resume: {candidate['filename']}",
            f"Skills: {candidate['skills']}",
            f"Keyword matches: {candidate['match_count']}",
            "-" * 45
        ])

    if not result["results"]:
        lines.append("No matching candidates found.")

    output_path = Path("output") / Path(output_filename).name
    write_result = write_file(str(output_path), "\n".join(lines))

    return {
        "success": write_result["success"],
        "report": write_result,
        "search_summary": result
    }
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a PDF, TXT, or DOCX file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"}
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a directory, optionally filtered by extension.",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {
                        "type": ["string", "null"]
                    }
                },
                "required": ["directory", "extension"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": "Search for a keyword inside a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_all_resumes",
            "description": "Search every resume in the resumes folder for a keyword.",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {"type": "string"}
                },
                "required": ["keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_keyword_report",
            "description": "Search all resumes and create a report in the output folder.",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {"type": "string"},
                    "output_filename": {"type": "string"}
                },
                "required": ["keyword", "output_filename"]
            }
        }
    }
]

TOOL_FUNCTIONS = {
    "read_file": read_file,
    "list_files": list_files,
    "write_file": write_file,
    "search_in_file": search_in_file,
    "search_all_resumes": search_all_resumes,
    "create_keyword_report": create_keyword_report
}



def execute_tool(name, arguments):
    function = TOOL_FUNCTIONS.get(name)

    if function is None:
        return {"success": False, "error": f"Unknown tool: {name}"}

    try:
        arguments = arguments.copy()

        # Handle directory arguments for resume listing
        if name == "list_files":
            directory = arguments.get("directory", "resumes")

            if not directory:
                directory = "resumes"

            directory = str(directory).strip()

            resume_aliases = [
                "resume folder",
                "resumes folder",
                "the resume folder",
                "the resumes folder"
            ]

            if directory.lower() in resume_aliases:
                directory = "resumes"

            if not Path(directory).exists() and "resume" in directory.lower():
                directory = "resumes"

            arguments["directory"] = directory
            arguments.setdefault("extension", None)

        # Handle resume filenames without the folder prefix
        if name in ["read_file", "search_in_file"]:
            filepath = Path(arguments["filepath"])

            if not filepath.is_absolute() and not filepath.exists():
                resume_path = Path("resumes") / filepath

                if resume_path.exists():
                    arguments["filepath"] = str(resume_path)

        return function(**arguments)

    except Exception as error:
        return {"success": False, "error": str(error)}


def process_request(messages):
    for _ in range(8):
        response = ollama.chat(
            model=MODEL,
            messages=messages,
            tools=TOOLS
        )

        assistant_message = response.message
        messages.append(assistant_message)

        tool_calls = assistant_message.tool_calls

        if not tool_calls:
            return assistant_message.content

        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\nExecuting tool: {tool_name}")

            result = execute_tool(tool_name, arguments)

            print(
                "Tool result:",
                json.dumps(result, default=str)[:500]
            )

            messages.append({
                "role": "tool",
                "name": tool_name,
                "content": json.dumps(result, default=str)
            })

    return "Maximum tool-calling steps reached."


def main():
    messages = [
        {
            "role": "system",
            "content": (
                "You are a Resume File Assistant. "
                "Help users read, list, search, and write resume files. "
                "Use the available tools whenever file operations are required. "
                "Resume files are stored in the resumes directory. "
                "Save generated reports in the output directory. "
                "When analyzing resumes, read their actual contents first. "
                "Never invent candidate details. "
                "You may call multiple tools to complete a request. "
                "Explain results clearly after using tools."
            )
        }
    ]

    print("\n===================================")
    print("       RESUME FILE ASSISTANT")
    print("===================================")
    print(f"Model: {MODEL}")
    print("Type 'exit' to close the assistant.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("\nAssistant: Goodbye!")
            break

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            answer = process_request(messages)
            print(f"\nAssistant: {answer}\n")

        except Exception as error:
            print(f"\nAssistant error: {error}\n")


if __name__ == "__main__":
    main()
