"""Score two fictional campus assistants using the same questions."""
from lab import DECLINE, TEST_IDS, load, report


def test_cases(records):
    return records


if __name__ == "__main__":
    cases = test_cases(load())
    report(cases)
