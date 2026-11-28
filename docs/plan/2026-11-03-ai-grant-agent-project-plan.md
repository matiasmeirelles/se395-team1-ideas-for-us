# AI Grant Agent Project Plan (final, post-audit)

Catalyst Collective · SE 395-2 · IDEAS For Us · Weeks 8–15 · Nov 3, 2026

> Copied into the repo on 2026-11-28 from the team's Claude Doc
> (https://claude.ai/artifact/Q57H9kxjHZMSgWNYukucrY). The Claude Doc is the live copy; this file is a snapshot.
> The audit it responds to is `2026-11-04-wrong-dependencies-audit.html` in this folder.

## Audit decisions

Most findings are accepted. T11 and T10 are cut, and the three findings the plan rejects are M11, M19 and the funder-type field.

| Finding | Decision |
| --- | --- |
| T11 Outcome insights is a suggestion engine on one debrief | Accepted: cut. Saves 6 h. |
| T10 Reviewer edits needs an editor no task builds | Accepted: cut. Replaced by one T4 paste subtask. |
| T8 retry loop turns the checker into a drafter | Accepted. Limit check is code, flag only. |
| T8 voice rating measures the Runway's draft | Accepted. Removed. |
| T4 to T8 voice dependency has no feature | Accepted. T4 is storage only. |
| T6 reused-passage detection needs an answers store | Accepted. Removed. T6 shows T8 and T9 flags. |
| T3 grant-level layout view is UI work for T5 and T6 | Accepted. Moved to the T1 schema doc. |
| T7 API option has no date; Runway integration doc | Accepted. API cut-off end of Week 10. |
| Partner time asked in 9 places | Accepted. Three planned touchpoints. |
| M11 voice examples have no consumer | Rejected. Storage only. |
| M19 funder type field | Rejected. No task is attached to it. |

The full list of 22 gaps and 13 wrong-dependency fixes is applied in the task entries below.

## Hours and owners

Committed: 121.5 h against about 120 h available (128 h minus half of Thanksgiving week for all four). This is a 1.5 h deficit. The team must pick a cut before Week 8 ends.

| Owner | Tasks | Hours |
| --- | --- | --- |
| Gabe | T1, T8 | 23 |
| Leo | T0, T3, T15, T16 | 31 |
| Tristan | T5, T6, T7, T12 | 35 |
| Charlotte | T2, T4, T9, T13, T14, T17 | 32.5 |

## Build order and checkpoints

| Task | Owner | Hours | Weeks |
| --- | --- | --- | --- |
| T0 Kickoff and partner inputs | Leo | 8 | 8–9 |
| T1 App foundation, storage, deploy | Gabe | 13 | 8–9 |
| T2 Light discovery and friction log | Charlotte | 3 | 8–9 |
| T3 Project Profile | Leo | 8 | 9–10 |
| T4 Context pack and voice pack | Charlotte | 4.5 | 9–10 |
| T5 Tracker and past-record import | Tristan | 14 | 10–11 |
| T8 Draft Checker (flags only) | Gabe | 10 | 10–12 |
| T9 Conditions Check | Charlotte | 12 | 10–12 |
| T6 Review Gate and export block | Tristan | 10 | 11–13 |
| T7 Airtable CSV export | Tristan | 3 | 12 |
| T12 Safety tests and checklist | Tristan | 8 | 9–14 |
| T14 Cold-user test | Charlotte | 2 | 13 |
| T13 Pilot on a live project | Charlotte | 7 | 14 |
| T15 Handoff | Leo | 10 | 14–15 |
| T16 Final presentation and report | Leo | 5 | 15 |
| T17 Weekly cadence and risk register | Charlotte | 4 | 8–15 |

**Checkpoints**

- End Week 9: host named (or laptop fallback recorded); schema doc signed; restriction list and five conditions received; baseline recorded.
- End Week 10: profile saves all eight inputs; Tracker stores records; app deployed with save, approval and export smoke test passing.
- End Week 12: direct export of an unapproved or changed record fails; Checker and Conditions Check pass seeded tests.
- End Week 13: feature freeze; safety tests and checklist pass; cold-user test done; staff walkthrough done.
- End Week 14: pilot complete; pass or fail recorded by the named decider.

## Phase 1. Set-up and foundation (Weeks 8–10)

### T0 Kickoff and partner inputs (Leo, 8 h, Weeks 8–9, depends on none)

**What I build:** No code. A signed one-page decisions record covering the go/no-go decider, pass/fail thresholds, data rules, hosting target or laptop fallback, API key owner and cost cap, restriction list, five seeded conditions, Airtable columns, sample grants, baseline timing, pilot project and deadline, win-ratio counting rule, the generated-drafts answer, amended success criteria, and a Weeks 8–15 calendar.

**Needed before starting:** A 15-minute call with Clay and Caroline. The Airtable column export. A JayBird credential date.

**Done when:** The record is saved to the repo and IDEAS's shared folder, and Clay or Caroline has acknowledged it in writing. Each field has a value or a named chase date with an owner. Open fields at the end of Week 9 use their stated fallback.

### T1 App foundation, storage, deploy (Gabe, 13 h, Weeks 8–10, depends on T0 hosting decision)

**What I build:** A Streamlit app with SQLite storage behind one interface, a Claude API wrapper that logs tokens and cost against the cap, an approver list in config, a schema doc with a layout note, and a deployment on the chosen host.

**Needed before starting:** Hosting decision by end of Week 8. API key from its named owner, stored outside the repo.

**Done when:** A fresh clone runs from the README. The deployed URL loads. A saved record survives a restart. Each Claude call appears in the cost log. A non-approver's approve is refused in a test. A simulated failed Claude call leaves the record "incomplete" and not approvable. All four members have signed the schema doc.

### T2 Light discovery and friction log (Charlotte, 3 h, Weeks 8–9, depends on none)

**What I build:** A friction-log template (one row per grant: step, pain point, time lost, suggested fix) and a findings list naming the profile fields and condition types each finding changes.

**Needed before starting:** Runway access and 4 grants in progress. One IDEAS meeting slot in Week 9.

**Done when:** At least 4 grants are logged. Each finding is linked to the T3 or T9 subtask it changes. Three grants have been shown at one IDEAS meeting and the feedback is logged.

### T3 Project Profile (Leo, 8 h, Weeks 9–10, depends on T1, T0, T2)

**What I build:** An intake form for the eight profile inputs, a restriction-list import and editable table, a date on every stored fact, and a one-click context block for the Runway.

**Done when:** A staff member completes a profile in under 10 minutes, timed from opening the blank form to saving all eight inputs. The Runway paste matches all eight inputs with no re-entry.

### T4 Context pack and voice pack (Charlotte, 4.5 h, Weeks 9–10, depends on T1, T0)

**What I build:** Storage for Clay's five grants as plain text, and a paste path that adds an approved answer with the approver's name and date. No feed to the Checker.

**Done when:** All five grants are stored and retrievable. A pasted answer appears with its approver and date. No upload step changes text silently.

## Phase 2. The floor: Tracker, Review Gate, export (Weeks 10–13)

### T5 Tracker and past-record import (Tristan, 14 h, Weeks 10–11, depends on T1, T0)

**What I build:** Grant records with the funder, deadline, status, amounts, submitted and decision dates, debrief score and notes. A monthly count and win ratio. A read-only CSV import of IDEAS's past records. Test records kept apart from real ones.

**Counting rule:** Count submissions by submission month. Win ratio = wins ÷ (wins + losses). Pending records are not decisions. With zero decisions, show "No decisions yet."

**Done when:** Every field saves and reloads. The seeded data gives the expected count and win ratio under the rule. The real debrief shows its score and notes.

### T6 Review Gate and export block (Tristan, 10 h, Weeks 11–13, depends on T5, T8, T9, T1)

**What I build:** Approve and deny by a named approver, with buttons shown only to approvers. The reviewer screen shows T8 flags and T9 conflicts. A fixed note on what the checks did and did not cover. Export enforced in the storage function. A "checks incomplete" status that blocks approval.

**Done when:** A direct call to export an unapproved record fails. A changed draft cannot export until a reviewer approves that version. Each approval stores the reviewer's name and time.

### T7 Airtable CSV export (Tristan, 3 h, Week 12, depends on T6, T0)

**What I build:** A CSV matching IDEAS's Airtable columns. The API option is pursued only if JayBird gives credentials by end of Week 10.

**Done when:** An approved sample with deliberately different dates and the debrief score of 84 imports into the Airtable test base. Every mapped field matches its source. The unapproved control record is absent.

## Phase 3. Drafting safeguards (Weeks 10–13)

### T8 Draft Checker, flags only (Gabe, 10 h, Weeks 10–12, depends on T1, T3, T4, T0)

**What I build:** A checker that reads a pasted draft, question and limit, and only flags: over-limit answers (code, no retry), invented numbers, dates and names (code match first, then model), unanswerable questions as gaps, and AI-sounding sentences from Caroline's patterns. It never rewrites text.

**Needed before starting:** Profile fields (T3). Test drafts and answer key from Tristan by Week 10. Caroline's patterns (T0).

**Done when:** Each planted false claim is flagged by its specific text. The correctly sourced figure is not flagged. The unanswerable question is marked as a gap. Draft text is unchanged before and after. Staff flag-usefulness fraction is recorded against the threshold IDEAS set in advance.

### T9 Conditions Check (Charlotte, 12 h, Weeks 10–12, depends on T0, T3, T2)

**What I build:** For each funder condition, a quote, a source pointer and a conflict decision against the restriction list. Quotes are verified as exact substrings. Funder AI-use rules are flagged for a human to confirm.

**Needed before starting:** Restriction list and five seeded conditions (T0). Four guidelines, the three no-policy guidelines, and the NIH NOT-OD-25-132 text.

**Done when:** For each of the five seeded conditions, the clause, location and conflict decision match a key written before the test. A second reviewer opens each pointer and confirms. Every quote is an exact substring. A guideline with embedded instructions gives unchanged flags.

## Phase 4. Verify, pilot, hand off (Weeks 9–15)

### T12 Safety tests and checklist (Tristan, 8 h, Weeks 9–14)

**What I build:** Four scripted tests for the never-cut safety criteria: an unapproved or changed record cannot export; zero invented facts pass on test drafts; 5 of 5 seeded conditions are caught on the key; every quote is an exact substring. Plus one checklist run by a non-author.

**Blocking issues, defined before the run:** a non-approver approves a draft; an unapproved export; an exposed key; prohibited community personal data. A blocker closes only after the failed check passes on rerun.

**Done when:** The four tests pass. The checklist is complete with no open blocker. A non-author has run it.

### T14 Cold-user test (Charlotte, 2 h, Week 13, depends on T3, T6, T15 draft guide)

**What I build:** A session with an unfamiliar tester using the draft guide and a sample project.

**Hint rule:** Text entry and labeled controls are allowed. Pointing to a button or explaining a field counts as a hint, and is logged with its step.

**Done when:** The tester saves a complete profile and records a review decision, both reopen and verify, with zero hints. Each blocking confusion is fixed before Week 14.

### T13 Pilot on a live project (Charlotte, 7 h, Week 14, depends on T5, T6, T8, T9, T12, T14, T0)

**What I build:** One live grant with a real deadline run through the tool. Steps timed against the baseline. An issue log.

**Time-saving rule:** Time runs from opening a completed draft to recording a review decision. Savings = (baseline minutes − pilot minutes) ÷ baseline minutes × 100. Estimated baselines are labeled. If steps cannot be compared, the result is "unverified."

**Done when:** Step timings are recorded. The decider has written pass or fail. No blocking issue is open.

### T15 Handoff (Leo, 10 h, Weeks 14–15, depends on T12, T13, T14)

**What I build:** One guide covering use and maintenance. Repo, host and API key transferred to IDEAS, with the key rotated. A named IDEAS owner and failure-contact path.

**Done when:** The T14 tester used the guide and its blocking gaps are fixed. The owner accepts in writing. Accounts are transferred and the key is rotated. JayBird has walked through the guide.

### T16 Final presentation and report (Leo, 5 h, Week 15, depends on T13, T12, T14, T0)

**What I build:** A results-versus-criteria table with each criterion marked met, not met or unverified, with evidence. A live demo. A section leading with what IDEAS can use.

### T17 Weekly cadence and risk register (Charlotte, 4 h, Weeks 8–15, no dependencies)

**What I build:** A three-bullet weekly status note with a living risk register. Three staff touchpoints booked in Week 8. Course deliverables confirmed. Pilot project selection tracked: candidate list Week 9, confirmed Week 11, replay fallback.

**Done when:** A note goes out every week. Each checkpoint has a pass or fail test. The touchpoints are held as booked.

## If hours run short

The team must cut one item before Week 8 ends:

1. T17 cut to 3 h
2. T16 cut to 4 h
3. Airtable API option stays closed
4. T8 AI-sentence flag (last to cut; it answers Caroline's concern)

Never cut: T5, T6, the T8 invented-fact check, the T9 seeded test, T12 safety tests, T13 pilot.

## Post-handoff list

- Outcome insights (T11), once five or more debriefs exist
- Reused-passage detection against an answers store
- Reviewer edit workflow
- Voice rating of the Runway draft
- Funder-type field
- Run-time measurement
- Grant Finder, its API client, source logging, source-mix report
- Gmail first-draft delivery; Draft Builder
- Email notifications and deadline reminders
- Admin page for roles; win/loss tagging; searchable documents; PDF and DOCX parsing
- Runway integration
- Log-only Tracker fallback

## Council suggestions deferred by the team

- Data-flow and NDA as a separate task
- Automated test harness (replaced by the T12 safety tests)
- Prompt and model strategy document (prompts stored as files; see T1)
- Budget for IDEAS staff time (see touchpoints in T0 and T17)
- Named backup for Gabe's AI work
- Decision log of cuts (the audit decisions table serves this)
- Error handling for API failures (now in T1)
