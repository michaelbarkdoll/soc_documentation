"""Lab 05. Run from the series folder with python 05-train/solved.py."""


def trainable(rank):
    """Count one 128 by rank matrix and one rank by 128 matrix for each of four projections, plus a three-class head with 128 inputs and three biases. Only ranks 2, 4 and 8 are supported. Raise ValueError otherwise."""
    if rank not in (2, 4, 8):
        raise ValueError("Unsupported rank.")
    return 4 * 2 * 128 * rank + 128 * 3 + 3


if __name__ == "__main__":
    print(trainable(4))
