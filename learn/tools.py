import re
from pathlib import Path

DIR = (Path(__file__).parent.parent / "notes").resolve()
print(DIR)
paths = DIR.glob("*.md")


# find the RE in 

rx = re.compile("Self-Correction",re.IGNORECASE)
string = "- **Chain-of-Thought (CoT)**: Encourages the model to show its work, improving reasoning quality for complex logical tasks."

if rx.search(string):
    print("Found")
else:
    print("Not Found")

filename = "02-Agent-Architectures.md"
file_path = DIR / filename

file_text = file_path.read_text()
lines = file_text.splitlines()
file_hit = []

for i , line in enumerate(lines, start=1):
    if rx.search(line):
        rel = file_path.relative_to(DIR)
        file_hit.append(f"{rel}:{i}: {line.strip()}")  

# print(file_hit)

# Check is it Stay inside notes
print(file_path.is_relative_to(DIR))
print(file_path.read_text()[:100])

## grep function

def grep(pattern:str,max_result=10):
    rx = re.compile(pattern,re.IGNORECASE)
    hits = []
    for path in sorted(DIR.rglob("*.md")):
        for i , line in enumerate(path.read_text().splitlines(),start=1):
            if rx.search(line):
                hits.append(f"{path.relative_to(DIR)}:{i}: {line.strip()}")  
                if len(hits) > max_result:
                    return hits
    
    return hits

def read_file(path):
    target = (DIR / path).resolve()
    if target.is_relative_to(DIR):
        return target.read_text()
    else:
        return f"This file isn't exist {target}."



# if __name__ == "__main__":
#     print(grep("Agent"))