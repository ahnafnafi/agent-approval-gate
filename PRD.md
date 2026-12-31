# Product requirements: agent approval gate

**Status:** portfolio exercise. The warehouse is invented. Statements marked *(to check)* are assumptions, not research findings.

## Problem

A medicine distributor wants an AI agent to reorder and move stock. Managers face a bad choice: approve everything by hand, which removes the benefit, or let the agent act alone, which risks a wrong order of controlled or expensive medicine.

## Users

- **Warehouse manager:** wants fewer routine approvals, and no surprises. *(to check)*
- **Quality officer:** must personally approve controlled medicine and batch releases. *(to check)*
- **Auditor:** needs to see who or what decided, when, and why.

**Not done yet:** interviews with people who work in a pharmacy, warehouse or distribution company, to replace these assumptions.

## Goal

Routine actions run in seconds. Risky ones always reach the right person, with a reason in plain words.

## Version 1 includes

- Five allowed actions: reorder, transfer, hold a batch, release a batch, ask for review
- Limits by value, by usual order size, and by daily total
- Special rules for controlled, cold-chain and short-dated products
- A log of every decision

## Version 1 leaves out, and why

| Left out | Reason |
| --- | --- |
| Price changes, deletions, outside emails | Hard to undo, and mistakes reach customers |
| Learning its own limits | A limit nobody chose is a limit nobody can defend |
| Using AI to judge risk | It could be talked round. Rules can be read and tested |

## Why rules and not AI?

The question "is this above 50,000 taka?" does not need AI. The agent brings judgement. The gate brings certainty.

## Main risks

| Risk | Response |
| --- | --- |
| Too many approvals, so people click yes without reading | Track approval time and rejection rate. Raise limits where nothing is ever rejected |
| Wrong data in the catalogue | Data older than 24 hours always goes to a person |
| Someone raises the limits quietly | The policy is a file with a version number, and every log entry records it |

## Rollout

1. **Weeks 1 to 4, shadow:** the gate decides but nothing runs. Compare with what managers did.
2. **Weeks 5 to 8:** only reorders run alone, at half the limit, in one warehouse.
3. **Weeks 9 to 12:** full limits, if the release checks still hold.
