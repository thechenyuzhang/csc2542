"""Compare the three probabilistic river encodings using exact decimals.

This reads only the small ground action subset in the assignment files.
It is not a PDDL solver.
"""
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def parse(source):
    tokens = re.findall(r"\(|\)|[^\s()]+", re.sub(r";[^\n]*", "", source.lower()))
    stack = [[]]
    for token in tokens:
        if token == "(":
            stack.append([])
        elif token == ")":
            if len(stack) == 1:
                raise ValueError("unexpected closing parenthesis")
            node = stack.pop()
            stack[-1].append(node)
        else:
            stack[-1].append(token)
    if len(stack) != 1 or len(stack[0]) != 1:
        raise ValueError("expected a single balanced domain")
    return stack[0][0]


def branches(action):
    effect = action[action.index(":effect") + 1]
    [choice] = [node for node in effect if node and node[0] == "probabilistic"]
    if len(choice) < 3 or len(choice) % 2 != 1:
        raise ValueError(f"malformed probabilistic effect in {action[1]}")
    weights = defaultdict(Decimal)
    for probability, result in zip(choice[1::2], choice[2::2]):
        weight = Decimal(probability)
        if not weight.is_finite() or not 0 <= weight <= 1:
            raise ValueError(f"invalid probability in {action[1]}")
        if result == ["not", ["alive"]]:
            key = "loss"
        elif result in (["on-far-bank"], ["on-island"]):
            key = result[0]
        else:
            raise ValueError(f"unexpected outcome in {action[1]}")
        weights[key] += weight
    if sum(weights.values()) > 1:
        raise ValueError(f"excess probability in {action[1]}")
    return weights


def compare(filename):
    domain = parse((ROOT / filename).read_text(encoding="utf-8"))
    actions = [node for node in domain if node and node[0] == ":action"]
    if sorted(action[1] for action in actions) != ["swim-island", "swim-river", "traverse-rocks"]:
        raise ValueError(f"{filename}: river actions do not match")
    outcomes = {a[1]: branches(a) for a in actions}
    rocks = outcomes["traverse-rocks"]
    via_island = rocks["on-island"] * outcomes["swim-island"]["on-far-bank"]
    return rocks["on-far-bank"] + via_island, outcomes["swim-river"]["on-far-bank"]


if __name__ == "__main__":
    print("domain | rocks then island if needed | direct swim")
    for name in ("old_river.prob.pddl", "river.multiprob.pddl", "river.prob.pddl"):
        rocks, direct = compare(name)
        print(f"{name} | {rocks:.3f} | {direct:.3f}")
