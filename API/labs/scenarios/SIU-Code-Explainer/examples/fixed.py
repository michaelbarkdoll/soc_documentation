files = ["main.py", "notes.md", "test_main.PY"]

for name in files:
    if name.lower().endswith(".py"):
        print(name)
