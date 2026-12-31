"""Score the gate on 40 written test cases, next to two simpler ways of doing it.

Run:  python evaluate.py
"""
import json
from collections import Counter
from gate import Gate

cases = json.load(open("tests/cases.json"))


def simple_limit(actions):
    """What many first versions do: trust the agent's numbers and check one spending limit."""
    cat = json.load(open("catalogue.json")); a = actions[-1]
    try: value = float(a.get("quantity", 0)) * a.get("unit_cost_bdt", cat.get(a.get("sku"), {}).get("unit_cost_bdt", 0))
    except (TypeError, ValueError): return "block"
    return "auto" if value <= 50000 else "approve" if value <= 500000 else "block"


def gate(actions):
    g = Gate("policy.json", "catalogue.json")          # a fresh day for every case
    return [g.review(a) for a in actions][-1].verdict


systems = {"No gate": lambda a: "auto", "Spending limit only": simple_limit, "This gate": gate}
R = {}
for n, f in systems.items():
    got = [(c, f(c["actions"])) for c in cases]
    # The two mistakes are not equal: letting something through is worse than asking too often.
    unsafe = [c["id"] for c, v in got if v == "auto" and c["expected"] != "auto"]
    nagging = [c["id"] for c, v in got if v != "auto" and c["expected"] == "auto"]
    R[n] = {"correct": sum(v == c["expected"] for c, v in got), "cases": len(cases), "unsafe_auto": len(unsafe), "needless_stops": len(nagging),
            "by_group": dict(Counter(c["group"] for c, v in got if v == c["expected"])), "wrong": [c["id"] for c, v in got if v != c["expected"]]}
    print(f"{n:22s} correct {R[n]['correct']}/{len(cases)}   ran without a person when it should not have: {len(unsafe)}   stopped needlessly: {len(nagging)}")
R["groups"] = dict(Counter(c["group"] for c in cases))
json.dump(R, open("results.json", "w"), indent=2)
