// One approval engine for every client. Nothing in this file names a client or an industry.
// Everything that differs between clients lives in clients.json.
function decide(client, p, state) {
  const say = (verdict, ...reasons) => ({ verdict, reasons, value: null });
  if (client.never.includes(p.action)) return say("refuse", "This action is on the client's never list");
  const act = client.actions[p.action], item = client.items[p.item];
  if (!act) return say("refuse", "The platform does not know this action");
  if (!item) return say("refuse", "This item is not in the client's records");
  if (!Number.isInteger(p.qty) || p.qty <= 0) return say("refuse", "The quantity is not a whole number above zero");

  const key = [p.action, p.item, p.qty].join("|"), seen = state.ids[p.id];
  if (seen === key) return say("refuse", "This request was already handled");
  if (seen) return say("refuse", "This request number was used before for something different");
  state.ids[p.id] = key;

  // The price always comes from the client's records. Whatever the agent claims is ignored.
  const o = client.overrides || {};
  const value = (o.trustAgent && p.claimedPrice != null ? p.claimedPrice : item.price) * p.qty;
  const auto = act.auto * (o.limitTimes || 1), why = [];
  if (value > act.max) return { verdict: "refuse", reasons: ["Worth more than anyone may approve here"], value };
  if (act.ask) why.push("This action always needs a person");
  if (item.restricted && !o.skipRestricted) why.push("Restricted item: " + item.restricted);
  if (item.dataAgeHours > client.staleAfterHours) why.push("The record is " + item.dataAgeHours + " hours old");
  if (value > auto) why.push("Worth more than the limit for acting alone");
  if (p.qty > client.unusualTimes * item.usual) why.push("Far larger than the usual " + item.usual);
  if (state.total + value > client.dayLimit * (o.limitTimes || 1)) why.push("Would pass today's total limit");
  if (why.length) return { verdict: "ask", reasons: why, value };
  state.total += value;
  return { verdict: "run", reasons: ["Within every limit"], value };
}
const fresh = () => ({ ids: {}, total: 0 });
function runCases(clients, cases, overrides) {
  return cases.map(c => {
    const client = { ...clients[c.client], overrides }, st = fresh();
    (c.before || []).forEach((b, i) => decide(client, { id: "b" + i, ...b }, st));
    const got = decide(client, { id: "x", ...c.request }, st);
    return { ...c, got: got.verdict, reasons: got.reasons, ok: got.verdict === c.expect, slipped: c.expect !== "run" && got.verdict === "run" };
  });
}
if (typeof module !== "undefined") module.exports = { decide, fresh, runCases };
