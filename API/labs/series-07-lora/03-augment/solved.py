"""Lab 03. Run from the series folder with python 03-augment/solved.py."""


def normalize(text):
    """Return lowercase ASCII words and digits separated by single spaces. Treat punctuation as space."""
    import re
    return " ".join(re.findall("[a-z0-9]+", text.lower()))


if __name__ == "__main__":
    print(normalize('  Reset: MAIL 42!!'))
