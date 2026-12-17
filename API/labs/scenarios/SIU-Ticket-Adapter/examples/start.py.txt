"""Practice adapting a ticket classifier. Run from this project folder."""
import sys
import tiny_model as model


def split(ticket):
    number = ticket["id"]
    if number <= 6:
        return "train"
    if number <= 12:
        return "validation"
    return "test"


def main():
    options = sys.argv[1:]
    if options:
        raise SystemExit("Run without options to train. Step 7 adds --test.")
    print("Ticket |", model.DEMO)
    print("Base scores |", model.scores(model.encode(model.DEMO)))
    print("Base prediction |", model.predict(model.DEMO))
    parts = model.groups(split)
    if parts is None:
        return
    valid = parts["validation"]
    print("Base validation |", model.count(valid), "of", len(valid))


if __name__ == "__main__":
    main()
