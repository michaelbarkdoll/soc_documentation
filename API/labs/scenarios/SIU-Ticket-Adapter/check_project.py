"""Check the finished exercise locally. This never writes to the saved adapter."""
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
import sys

import adapt
import tiny_model as model


def require(ok, hint):
    if not ok:
        raise SystemExit("Check " + hint)


def main():
    parts = model.groups(adapt.split)
    expected = {"train": set(range(1, 7)), "validation": set(range(7, 13)),
                "test": set(range(13, 19))}
    require(parts is not None, "the split by thread in step 3.")
    for name, ids in expected.items():
        require({row["thread"] for row in parts[name]} == ids, "the thread groups.")
    require([len(parts[k]) for k in expected] == [9, 6, 6], "the original tickets.")
    require(hasattr(adapt, "choose"), "the choose function in step 5.")
    first = model.train(parts["train"], rank=1)
    second = model.train(parts["train"], rank=2)
    valid = parts["validation"]
    require(model.count(valid) == 4 and model.count(valid, first) == model.count(valid, second) == 6,
            "the supplied validation data and training code.")
    require(adapt.choose(first, second, valid) == first, "the tie rule in step 5.")
    # In this extra example the second candidate really is better.
    zero = ([[0.0] * 8], [[0.0], [0.0], [0.0]])
    require(adapt.choose(zero, second, valid) == second, "whether choose compares scores.")
    require(adapt.choose(first, zero, valid) == first,
            "the score comparison in Step 5. Keep rank 1 when it scores higher.")
    saved = model.load()
    require(saved == first, "the selected adapter. Save it with adapt.py before testing.")
    require(model.predict(model.DEMO, saved) == "Accounts" and
            model.predict(model.DEMO) == "Printing", "turning the adapter on and off.")
    # Exercise the student's actual training path. Intercept save so the
    # checker can examine the choice without replacing the student's file.
    training = StringIO()
    with patch.object(sys, "argv", ["adapt.py"]), redirect_stdout(training), \
         patch.object(model, "save") as save, patch.object(model, "load", return_value=saved) as load, \
         patch.object(model, "predict", wraps=model.predict) as predict:
        adapt.main()
    require(save.call_count == 1 and save.call_args.args == (first,) and load.called,
            "the save and reload lines in Step 6. Save the chosen adapter, then load it.")
    lines = training.getvalue().splitlines()
    require("Same factors | True" in lines and "Loaded | Accounts" in lines,
            "the Step 6 comparison. Predict with the adapter you just loaded.")
    calls = [c.args for c in predict.call_args_list if c.args and c.args[0] == model.DEMO]
    require(calls and calls[-1] == (model.DEMO,) and "Off | Printing" in lines,
            "the Off line in Step 6. Use model.predict(model.DEMO) without the adapter.")
    require(len(calls) >= 2 and len(calls[-2]) == 2 and calls[-2][1] is saved,
            "the Loaded line in Step 6. Pass loaded from model.load() to model.predict.")
    for bad in (["--Test"], ["--tset"], ["--test", "extra"]):
        with patch.object(sys, "argv", ["adapt.py", *bad]), redirect_stdout(StringIO()), \
             patch.object(model, "train") as train, patch.object(model, "save") as save, \
             patch.object(model, "report") as report:
            try:
                adapt.main()
            except SystemExit as error:
                require(error.code not in (0, None), "the invalid option message.")
            else:
                require(False, "the option check in Step 7. Stop on an unexpected option.")
            require(not (train.called or save.called or report.called), "the option check before training or testing.")
    result = StringIO()
    with patch.object(sys, "argv", ["adapt.py", "--test"]), redirect_stdout(result):
        with patch.object(model, "train", side_effect=SystemExit("Stop before retraining in test mode.")), \
             patch.object(model, "save", side_effect=SystemExit("Do not save in test mode.")), \
             patch.object(model, "report", wraps=model.report) as report:
            adapt.main()
            require(report.call_count == 1 and report.call_args.args == (parts["test"], saved),
                    "the --test block in step 7.")
    require("Test | base 3/6 | adapted 5/6" in result.getvalue(), "the held-out report.")
    print("PASS | Thread split, rank choice, saved adapter, rollback and held-out report.")


if __name__ == "__main__":
    main()
