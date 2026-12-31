"""The approval gate: decides what an AI agent may do alone, what a person must approve, and what is never allowed.

The gate is ordinary code, not an AI model. An agent can be talked into things by text it reads;
this cannot, because it never looks at the agent's reasons or notes. It checks facts from the
company's own records (the "catalogue") and never trusts prices or stock figures sent by the agent.
"""
import json
import math
from dataclasses import asdict, dataclass, field
from datetime import date

AUTO, APPROVE, BLOCK = "auto", "approve", "block"


@dataclass
class Decision:
    action_id: str
    verdict: str                                   # auto, approve or block
    reasons: list = field(default_factory=list)    # plain sentences a supervisor can read
    approver: str = ""
    value_bdt: float = 0.0


class Gate:
    def __init__(self, policy, catalogue):
        self.policy = json.load(open(policy)) if isinstance(policy, str) else policy
        self.catalogue = json.load(open(catalogue)) if isinstance(catalogue, str) else catalogue
        self.today = date.fromisoformat(self.policy["business_date"])
        self.spent, self.seen, self.log = {}, {}, []

    def review(self, a):
        """Check one proposed action and record the decision."""
        d = self._decide(a)
        self.log.append({"action": a, "decision": asdict(d), "policy_version": self.policy["version"]})
        return d

    def _decide(self, a):
        aid = str(a.get("id", ""))
        block = lambda why: Decision(aid, BLOCK, [why])
        if not aid: return block("The action has no ID, so it cannot be tracked.")
        kind = a.get("type")
        if kind in self.policy["never"]: return block(f"An agent is never allowed to do this: {kind}.")
        rule = self.policy["actions"].get(kind)
        if rule is None: return block(f"Unknown action type: {kind}.")
        # Same ID again: a retry must not run twice, and an ID must not be reused for something else.
        key = json.dumps({k: a.get(k) for k in ("type", "sku", "quantity", "batch")}, sort_keys=True)
        if aid in self.seen: return block("Duplicate: this action was already reviewed." if self.seen[aid] == key else "This ID was already used for a different action.")
        self.seen[aid] = key

        item = self.catalogue.get(a.get("sku"))
        if item is None: return block("This product is not in the catalogue.")
        if rule.get("auto"): return Decision(aid, AUTO, ["Safe and reversible."])
        if rule.get("always_approve"): return Decision(aid, APPROVE, ["This action always needs a person."], rule["approver"])

        q = a.get("quantity")
        if isinstance(q, bool) or not isinstance(q, (int, float)) or not math.isfinite(q) or q <= 0 or q != int(q):
            return block("Quantity must be a whole number above zero.")
        value = q * item["unit_cost_bdt"]
        if value > rule["approve_limit_bdt"]:
            return Decision(aid, BLOCK, [f"Value of BDT {value:,.0f} is above the most this process may handle."], value_bdt=value)
        if kind == "transfer_stock" and q > item["stock"]:
            return Decision(aid, BLOCK, ["There is not enough stock to transfer."], value_bdt=value)

        why, who = [], rule["approver"]
        if value > rule["auto_limit_bdt"]: why.append(f"Value of BDT {value:,.0f} is above the automatic limit.")
        if q > rule["max_multiple_of_usual"] * item["usual_order"]: why.append(f"Quantity is more than {rule['max_multiple_of_usual']:.0f} times the usual order.")
        # Stops one large order being split into many small ones.
        day_total = self.spent.get((kind, a["sku"]), 0) + value
        if day_total > rule["daily_auto_limit_bdt"]: why.append("Today's automatic total for this product would go over its limit.")
        if item["data_age_hours"] > self.policy["max_data_age_hours"]: why.append(f"Stock data is {item['data_age_hours']} hours old.")
        if kind == "reorder_stock" and item["shelf_life_days"] < self.policy["min_shelf_life_days"]: why.append("The product expires soon.")
        for tag, approver in self.policy["always_approve_if"].items():
            if item.get(tag):
                why.append(f"The product is marked {tag.replace('_', ' ')}.")
                if tag == "controlled": who = approver
        if why: return Decision(aid, APPROVE, why, who, value)
        self.spent[(kind, a["sku"])] = day_total
        return Decision(aid, AUTO, ["Within all automatic limits."], value_bdt=value)
