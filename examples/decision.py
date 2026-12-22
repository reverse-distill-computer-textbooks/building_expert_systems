"""Inspect fixed three-valued evidence and report fired rule IDs."""
import sys


def recommend(case):
    seal, weight, accept, reject, damage = case
    active = [
        (1, "RELEASE", seal == weight == "Y"),
        (1, "HOLD", "N" in (seal, weight)),
        (2, "RELEASE", accept == "Y"),
        (2, "HOLD", reject == "Y"),
        (2, "HOLD", damage == "Y"),
    ]
    fired = [(i, priority, action) for i, (priority, action, enabled) in
             enumerate(active, 1) if enabled]
    priority = max((p for _, p, _ in fired), default=0)
    actions = {action for _, p, action in fired if p == priority}
    action = "REVIEW" if not actions else actions.pop() if len(actions) == 1 else "CONFLICT"
    trace = ",".join(str(i) for i, _, _ in fired) or "-"
    return f"{action} {priority} {trace}"


def main():
    for line in sys.stdin:
        case = line.rstrip("\r\n")
        if len(case) != 5 or any(c not in "UNY" for c in case):
            sys.exit("expected five evidence symbols from UNY")
        print(recommend(case))


if __name__ == "__main__":
    main()
