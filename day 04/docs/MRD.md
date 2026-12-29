# Market requirements: PolicyDesk

> Status: Draft before live staff interviews. Every statement below is marked **ASSUMPTION** (to be replaced with **MY ANSWER** / interview findings), and every number is marked **assumed** (to be replaced with **measured** after interviewing 5 staff members).

## Problem
Employees lose time digging through scattered policy folders or messaging HR, IT, and Finance on chat for routine rules (such as leave, travel, or vendor approval limits). Support teams answer the same policy questions over and over, and informal chat replies can conflict depending on who responds. *(ASSUMPTION)*

## Users and current workarounds
| User | Who they are & what they need | Current workaround & pain |
| --- | --- | --- |
| Employee | Any signed-in staff member who needs a quick, trustworthy policy answer with proof (document title and section). *(ASSUMPTION)* | Searches shared drives/wikis or pings HR/IT/Finance on chat and waits for a reply. *(ASSUMPTION)* |
| Support agent | Helpdesk staff (HR, IT, Finance, Facilities) who need fewer repeat policy questions and cleanly routed tickets. *(ASSUMPTION)* | Answers identical policy questions daily and manually re-assigns misrouted tickets. *(ASSUMPTION)* |
| Administrator | Policy owners and ops leads who need strict department access boundaries, predictable AI spend, and an audit log. *(ASSUMPTION)* | Relies on folder permissions with no central log of who asked what or what changed. *(ASSUMPTION)* |

## Alternatives, including doing nothing
| Option | Strengths | Weaknesses |
| --- | --- | --- |
| Do nothing (folders + chat) | Zero build or hosting cost *(assumed: \$0)*. *(ASSUMPTION)* | Slow answers, inconsistent guidance, and repeated interruptions continue. *(ASSUMPTION)* |
| Better folder search or static FAQ | Cheap, predictable, no model risk. *(ASSUMPTION)* | Staff still read long files; FAQs fall behind policy edits. *(ASSUMPTION)* |
| Buy an off-the-shelf Q&A SaaS | Fast initial setup. *(ASSUMPTION)* | Per-seat cost, external data residency concerns, and vendor lock-in. *(ASSUMPTION)* |
| Build PolicyDesk | Enforces tenant and department access before search, cites sections, and tracks cost/audit. *(ASSUMPTION)* | Engineering time and ongoing model/hosting spend. *(ASSUMPTION)* |

## Intent
Let staff ask policy questions in plain English and receive a short answer with clickable document/section citations drawn **only** from documents they are allowed to read; when no readable policy answers the question, state that clearly without calling the model to guess and draft a routed support ticket created only after user confirmation. *(ASSUMPTION)*

## Success measures (pilot targets)
- **60%** *(assumed)* or more of pilot questions answered with an accurate document and section citation.
- **30%** *(assumed)* fewer repeat policy questions reaching the helpdesk after **1 month** *(assumed)* of pilot use.
- **0** *(assumed)* answers exposing text or citations from a document outside the user's allowed departments or tenant.
- **95%** *(assumed)* of replies returned within **3 seconds** *(assumed)* during pilot traffic.

## Stop conditions
- Fewer than **40%** *(assumed)* of pilot questions receive a correct cited answer after **2 rounds** *(assumed)* of retrieval and prompt fixes.
- **1 or more** *(assumed)* confirmed access leaks across departments or tenants that cannot be fixed and locked down with an automated test.
- Monthly AI and hosting running cost exceeds the estimated value of staff time saved over **1 month** *(assumed)*.

## Three reasons the idea could fail
1. **Outdated or messy policy docs**: If source policies are stale, contradictory, or stuck in unindexed scans, citations will be wrong or missing and staff will stop trusting the tool. *(ASSUMPTION)*
2. **Chat habit inertia**: Staff may keep messaging colleagues on Slack/Teams because asking a person handles edge cases without opening a separate app. *(ASSUMPTION)*
3. **Access-control or safety breach**: A single leak showing Finance or HR-restricted text to an unauthorized employee would force an immediate shutdown. *(ASSUMPTION)*

## Interview plan (target: 5 staff members, *assumed*)
1. Tell me about the last time you needed a company policy rule—what did you try first, and what workaround did you fall back to?
2. Roughly how many minutes did it take *(to measure)*, and how did you confirm the answer was current?
3. What would make you distrust an automated policy answer even if it showed a source?
