from pathlib import Path

program = Path("route.py").read_text(encoding="utf-8-sig")
question = (
    "Explain this Python program in plain English for a beginner. "
    "Which names appear in the output and why? "
    "Use no more than three sentences.\n\n"
    + program
)
print(question)
