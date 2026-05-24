import re
from pathlib import Path

DIR = (Path(__file__).parent.parent / "notes").resolve()


def list_all_files(pattern: str = "*.md") -> list[str]:
    """
    Lists all files in the notes directory that match the given glob pattern.
    
    Args:
        pattern: The glob pattern to match files (e.g., "*.md", "*memory*").
    
    Returns:
        A sorted list of relative file paths.
    """
    return sorted(str(path.relative_to(DIR)) for path in DIR.glob(pattern))

def grep(pattern: str, max_result: int = 10) -> list[str]:
    """
    Searches for a query within all markdown files in the notes directory.
    
    Args:
        pattern: The regular expression pattern to search for.
        max_result: The maximum number of matches to return.
    
    Returns:
        A list of matching lines with file names and line numbers.
    """
    rx = re.compile(pattern, re.IGNORECASE)
    hits = []
    for path in sorted(DIR.rglob("*.md")):
        for i, line in enumerate(path.read_text().splitlines(), start=1):
            if rx.search(line):
                hits.append(f"{path.relative_to(DIR)}:{i}: {line.strip()}")  
                if len(hits) >= max_result:
                    return hits
    
    return hits

def read_file(path: str) -> str:
    """
    Reads and returns the full content of a specified file within the notes directory.
    
    Args:
        path: The relative path of the file to read.
    
    Returns:
        The content of the file or an error message if access is denied or the file is missing.
    """
    target = (DIR / path).resolve()
    if not target.is_relative_to(DIR):
        return f"Error: Access denied. Path '{path}' is outside the allowed directory."
    if not target.is_file():
        return f"Error: File '{path}' does not exist or is a directory."
    return target.read_text()
    


if __name__ == "__main__":
    print(DIR)
    # print(list_all_files())
    print(grep("agentic Ai"))
   # print(read_file("test.md"))
    
