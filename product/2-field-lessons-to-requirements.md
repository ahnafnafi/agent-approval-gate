# From field lessons to platform requirements

*The lessons come from my own portfolio projects on public data and one app for a family business. They are not live client deployments.*

A client asks for a feature. The platform needs the requirement underneath it.

| Where | What I found | Tempting one-off fix | Platform requirement |
| --- | --- | --- | --- |
| **Garments** | 56% of sewing records sit almost exactly on target, so they may not show what really happened | Clean this factory's file | **Check whether data is believable** before any agent uses it, and tell the client when it is not |
| **Pharmaceuticals** | The forecast with the smallest error was not the one chosen for ordering. A seasonal model met the same demand with 5 to 7% less stock | Swap the model for this pharmacy | **Judge models on the client's outcome,** such as stock left over, not only on error |
| **Logistics** | Only a licensed agent may file a customs declaration, however good the software is | Hide the button in one app | **A never list for every client,** which no setting or agent can override |
| **Retail** | 10% of customers bring in 60% of the revenue | A special rule for VIP customers | **Limits that depend on who is affected,** not only on the amount *(not built yet)* |
| **All** | A method that looked accurate still failed a test where the right answer was zero | Explain it in the report | **Every claim of impact needs a check** that should show nothing |

## What I would build first

**The never list,** because the harm is legal and cannot be undone. It is in the demo. Next is the believable-data check, because every other feature depends on the data.

## What I would leave as a client setting

Limits, item lists, who approves what, and the wording of messages. These differ for good reasons, and a client should be able to change them without us.
