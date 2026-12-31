const { decide, fresh, runCases } = require("./engine.js");
const clients = require("./clients.json"), cases = require("./cases.json"), assert = require("assert");
const show = (name, o) => { const r = runCases(clients, cases, o); console.log(name.padEnd(34), "correct", r.filter(x => x.ok).length + "/" + r.length, " risky actions that ran alone", r.filter(x => x.slipped).length + "/" + r.filter(x => x.expect !== "run").length); return r; };
const r = show("Normal settings"); r.filter(x => !x.ok).forEach(x => console.log("WRONG", x.client, x.title, x.got, x.expect));
show("Limits doubled", { limitTimes: 2 }); show("Limits five times higher", { limitTimes: 5 }); show("Trusting the agent's price", { trustAgent: true }); show("No restricted-item check", { skipRestricted: true });
assert(r.every(x => x.ok));
// 20,000 random requests: the daily limit always holds, and a bigger request is never treated more loosely
const rank = { run: 0, ask: 1, refuse: 2 }; let n = 0;
for (const c of Object.values(clients)) for (let day = 0; day < 50; day++) { const st = fresh();
  for (let k = 0; k < 100; k++) { n++; const a = Object.keys(c.actions), i = Object.keys(c.items), p = { id: "r" + k, action: a[Math.random() * a.length | 0], item: i[Math.random() * i.length | 0], qty: 1 + Math.random() * 400 | 0 };
    const big = decide(c, { ...p, qty: p.qty * 2 }, JSON.parse(JSON.stringify(st))), now = decide(c, p, st);
    assert(rank[big.verdict] >= rank[now.verdict]); assert(st.total <= c.dayLimit); } }
console.log(n + " random requests passed");
const fs = require("fs"); console.log("Engine lines:", fs.readFileSync(__dirname + "/engine.js", "utf8").trim().split("\n").length, " Industry names in engine:", Object.keys(clients).filter(k => fs.readFileSync(__dirname + "/engine.js", "utf8").includes(k)).length);
for (const [k, c] of Object.entries(clients)) { let s = 0; const w = v => typeof v === "object" ? Object.values(v).forEach(w) : s++; w(c); console.log(" ", k, "settings:", s); }
