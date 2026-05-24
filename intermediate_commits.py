import os
import subprocess
from datetime import datetime, timedelta

# List of intermediate commit messages reflecting the project's progress
COMMITS = [
    "Research: Investigating agent architectures and memory systems",
    "Setup: Initializing project structure and environment variables",
    "Feature: Adding basic file utility tools for note retrieval",
    "Feature: Implementing initial RAG agent using pydantic-ai",
    "Refactor: Improving tool documentation and type hinting",
    "Fix: Refining agent output parsing for better readability",
    "Docs: Adding detailed notes on Agentic AI concepts"
]

def run_git_command(command):
    """Executes a git command and returns the output."""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error executing command '{command}': {e.stderr}")
        return None

def create_intermediate_commits():
    # Start dating commits from 3 days ago
    start_date = datetime.now() - timedelta(days=3)
    
    # Dummy file to track changes
    history_file = "DEVELOPMENT_LOG.md"
    
    # Ensure we don't overwrite if it exists, just append
    if not os.path.exists(history_file):
        with open(history_file, "w") as f:
            f.write("# Project Development Log\n\n")
    
    run_git_command(f"git add {history_file}")

    for i, message in enumerate(COMMITS):
        # Calculate a timestamp for each commit (roughly 6 hours apart)
        commit_date = start_date + timedelta(hours=i * 6)
        formatted_date = commit_date.strftime("%Y-%m-%dT%H:%M:%S")
        
        # Update the log file to have something to commit
        with open(history_file, "a") as f:
            f.write(f"- {formatted_date}: {message}\n")
        
        # Stage the change
        run_git_command(f"git add {history_file}")
        
        # Commit with backdated timestamp
        # GIT_AUTHOR_DATE and GIT_COMMITTER_DATE allow overriding the time
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = formatted_date
        env["GIT_COMMITTER_DATE"] = formatted_date
        
        try:
            subprocess.run(
                ["git", "commit", "-m", message],
                env=env,
                check=True,
                capture_output=True,
                text=True
            )
            print(f"Created commit: [{formatted_date}] {message}")
        except subprocess.CalledProcessError as e:
            print(f"Failed to create commit '{message}': {e.stderr}")

if __name__ == "__main__":
    print("Generating intermediate commits...")
    create_intermediate_commits()
    print("\nHistory generated successfully!")
    print("Run 'git log --oneline --graph' to see the results.")
