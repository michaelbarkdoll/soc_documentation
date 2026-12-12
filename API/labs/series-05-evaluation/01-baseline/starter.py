"""Practice the risk rubric. The shared evaluator handles question selection."""

from runner import load_lab

exercise = load_lab("01")


def cost(reference, selected):
    """Assign 0 for agreement, 5 for answering an unknown, 1 for an
    unnecessary refusal and 3 for citing the wrong passage. NONE means
    no answer. Handle agreement before either kind of disagreement.
    """
    # TODO. Replace this flat penalty with the four rules above.
    return int(reference != selected)


def run(api=None, change=False):
    return exercise.evaluate(api, change, cost)
