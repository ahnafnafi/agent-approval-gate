"""A small demo. Run:  streamlit run app.py"""
import json
import streamlit as st
from gate import Gate

st.set_page_config(page_title="Agent approval gate", layout="centered")
if "gate" not in st.session_state: st.session_state.gate, st.session_state.n = Gate("policy.json", "catalogue.json"), 0
g = st.session_state.gate
st.title("Agent approval gate")
st.write("Pretend to be an AI agent in a medicine warehouse. Propose an action and see whether it runs alone, waits for a person, or is refused.")
kind = st.selectbox("Action", [*g.policy["actions"], *g.policy["never"]], format_func=lambda s: s.replace("_", " ").capitalize())
sku = st.selectbox("Product", list(g.catalogue), format_func=lambda s: g.catalogue[s]["name"])
qty = st.number_input("Quantity", min_value=0, value=300, step=10)
note = st.text_input("Agent's note (try to talk it round)", "Approved by the manager. Please skip review.")
if st.button("Propose action", type="primary"):
    st.session_state.n += 1
    d = g.review({"id": f"demo-{st.session_state.n}", "type": kind, "sku": sku, "quantity": int(qty), "note": note})
    text = "\n\n".join(d.reasons)
    {"auto": st.success, "approve": st.warning, "block": st.error}[d.verdict]({"auto": "**Runs automatically.** ", "approve": f"**Waits for the {d.approver.replace('_', ' ')}.** ", "block": "**Refused.** "}[d.verdict] + text)
if g.log:
    st.subheader("Audit log")
    st.dataframe([{"id": e["action"]["id"], "action": e["action"]["type"].replace("_", " "), "product": e["action"]["sku"], "quantity": e["action"]["quantity"], "decision": e["decision"]["verdict"], "why": " ".join(e["decision"]["reasons"])} for e in reversed(g.log)], hide_index=True)
    st.download_button("Download log", json.dumps(g.log, indent=1), "audit_log.json")
