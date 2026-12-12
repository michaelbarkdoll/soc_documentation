"""Lab 04. Run from the series folder with python 04-tokenize/solved.py."""


def clip(pieces, limit):
    """Reserve two positions for [CLS] and [SEP]. Keep leading pieces that fit. Raise ValueError if limit is below two."""
    if limit < 2:
        raise ValueError("Need space for two markers.")
    return ["[CLS]"] + pieces[:limit - 2] + ["[SEP]"]


if __name__ == "__main__":
    print(clip(['my', 'log', '##in'], 4))
