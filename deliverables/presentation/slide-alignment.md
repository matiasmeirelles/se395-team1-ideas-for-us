# Final deck vs. what is on record

Written 2026-11-28. Compares each slide in the draft final deck
(https://claude.ai/artifact/PkN5SwD1XRUVAyFccCHhpB, 14 slides) with everything the team has on record:

- **Repo:** partner brief, discovery findings, Lab 7 synthetic feedback, and the files added on 2026-11-28 (see the list at the end).
- **Google Drive:** every file changed or opened since Sep 1, about 196 in total. Only these are about IDEAS For Us:
  the Team Working Agreement, Gabe's Lab 4 notes, the Lab 7 reflection, two Kroger draft docs, and the opportunity-analysis
  doc (already in the repo).
- **Claude artifacts:** the Grant Runway, the Nov 3 project plan, the Wrong Dependencies Audit, and six grant-draft docs.

**Not found anywhere:** the October proposal (its success criteria and timeline as written), any measured results, notes
from an IDEAS staff member trying the tool, the group ethical review, a pilot record, a handoff guide, and any code for the
Streamlit app in the Nov 3 plan (`src/` held nothing until the Runway snapshot was added). Those may be in a teammate's Drive.

**Key:** ✅ supported · 🟡 partly supported or needs checking · ❌ missing or contradicted

## Summary

| # | Slide | Status | Biggest issue |
|---|---|---|---|
| 1 | Title | 🟡 | Name the tool: it is the **IDEAS Grant Runway** |
| 2 | Partner & problem | 🟡 | Facts check out; the partner's own words on the problem are still missing |
| 3 | Current state | 🟡 | Partner-sourced map has 3 steps; "Check" and "Airtable" come from our plan, not from IDEAS |
| 4 | What we proposed | 🟡 | Matches the Nov 3 plan; the October proposal itself is missing |
| 5 | Stays human | ✅ | Every card traces to the plan or Lab 7 |
| 6 | Success criteria | 🟡 | Targets match the plan; 2 plan criteria are missing from the slide |
| 7 | Timeline | 🟡 | Matches the plan; no evidence the Week 10 app checkpoint was met |
| 8 | Live demo | ❌ | Only the Runway is shown to exist; 3 of the 4 table rows have no build evidence |
| 9 | What changed | ❌ | None of the 4 Lab 7 fixes is in the published Runway; no partner tryout on record |
| 10 | Results | ❌ | No measurements on record; most rows will be "Unverified" |
| 11 | Risks | 🟡 | Risks are sourced; the "audit" on file is a dependency audit, not the ethical review |
| 12 | Recommendation | ❌ | Nothing on record yet |
| 13 | Handoff | ✅ | Matches the plan's handoff task and cut list |
| 14 | SDGs | 🟡 | No SDG mapping on record; the grants we actually drafted point to SDG 2 and 12 |

## Slide by slide

### 1. Title 🟡
- ✅ Team name "Catalyst Collective" and the four members match the Team Working Agreement (Sep 24).
- ✅ Partner contacts Clayton Ferrara and Caroline (COO) match the partner brief.
- 🟡 The tool on record is the **IDEAS Grant Runway** (`src/grant-runway/`). The headline could name it: "IDEAS Grant Runway: finding, checking and tracking grants for IDEAS For Us".

### 2. Partner and problem 🟡
- ✅ UN-accredited, founded 2008 at UCF, Orlando HQ, ~40 countries, Fleet Farming, Clay's other companies: all in `partner-brief/organization-overview.md` and `constraints.md`.
- ✅ The "team member / adversary" quote is in `partner-brief/key-quotes.md`.
- ➕ Available but not used: the five pillars (energy, water, food, waste, ecology), from the Kroger draft.
- ➕ Available but not used: "about $1.6 million in grants from 31 funders since 2020; annual budget about $1.16 million (FY2024)", from the Kroger draft. ⚠️ Lab 7 lists IDEAS's budget as an **open question for staff**, so confirm the figure with IDEAS before putting it on a slide.
- ❌ The problem in the partner's own words is still missing. The closest quote on record is Clay's: "Most agencies and foundations have no AI policies yet." Check the class-visit transcript (`partner-brief/class-visit-transcript.md`) and Charlotte's partner emails for a quote about grants.

### 3. Current state 🟡
- ✅ Gabe's Lab 4 map, the one partner-sourced workflow on record: **Person finds it → Write the paper → Review the paper**. It also notes grants come from "websites, across multiple platforms" and filtering by "internal rules for what kind of grants they need", across federal and statewide funders.
- 🟡 The deck's 5 steps add **Check** (eligibility) and **Track in Airtable**. Airtable comes from the plan (T7), and the eligibility pain comes from the Lab 7 persona, which is synthetic. Either cite Leo's operations map and Charlotte's pain points for those steps, or cut the slide back to Lab 4's three steps.
- ❌ "Where it breaks" and "what it costs" have no partner data on record. The Lab 7 persona's "30 minutes on a California-only grant" is invented, so don't present it as IDEAS's experience.

### 4. What we proposed 🟡
- ✅ All 6 components match Nov 3 plan tasks: Project Profile (T3), Conditions Check (T9), Draft Checker (T8), Review Gate (T6), Tracker + Airtable export (T5, T7).
- 🟡 In the plan, the **Grant Runway is an existing input, not a planned build**: T2 needs "Runway access", T3 makes "a context block for the Runway", and "Runway integration" is on the post-handoff list. If the October proposal pitched the Runway itself, keep the card; if not, the slide is mixing two things.
- ✅ The MVP line matches the plan's "never cut" list (T5, T6, the T8 invented-fact check, the T9 seeded test, T12 safety tests, T13 pilot). The slide leaves out T12 and T13.
- ❌ The October proposal is not on record. T0 includes "amended success criteria", so the October wording and the Nov 3 targets may differ.

### 5. What stays human ✅
- ✅ Submitting: in the Lab 7 test, the Runway's packets said "Nothing has been submitted. A person reviews and submits." (The packets are separate files of the artifact and are not in the `index.html` snapshot.)
- ✅ Approving: T6, "approve and deny by a named approver".
- ✅ Funder AI rules: T9, "Funder AI-use rules are flagged for a human to confirm."
- ✅ Go or no-go: T0 and T13, "the named decider".
- ✅ Money: Lab 7 asks "Who is allowed to approve a match?"
- ✅ The story: Clay's quotes on detail and "heart and soul". There's also evidence: Gabe rewrote the Kroger draft in his own words (`deliverables/grant-drafts/`).

### 6. Success criteria 🟡
- ✅ All 7 rows match "Done when" lines in the plan: T6/T12 export block; T8/T12 zero invented facts; T9/T12 5 of 5 conditions; T9 exact quotes; T3 under 10 minutes; T14 zero hints; T13 time-saving formula.
- ➕ In the plan but not on the slide: **T8 "staff flag-usefulness fraction recorded against the threshold IDEAS set in advance"**, and **T7 "approved sample imports into Airtable; the unapproved control record is absent"**.
- 🟡 The audit says T8 had a "4/5 voice threshold"; the plan removed the voice rating. Say so if the October proposal listed it.
- ❌ The October wording is not on record.

### 7. Timeline 🟡
- ✅ The six checkpoints match the plan (end of Weeks 9, 10, 12, 13, 14, plus T15 handoff in Weeks 14–15).
- 🟡 The Week 10 checkpoint ("app deployed with save, approval and export smoke test passing") has no evidence: no Streamlit code or deployment is in the repo. Mark it "Missed" unless a teammate has the app.
- ➕ A real change to report: the audit (Nov 4) cut T10 and T11 and re-ordered dependencies so the pilot could start safely.

### 8. Live demo ❌
- ✅ **Grant Runway** exists and runs (`src/grant-runway/index.html`): a "This week" view, a requirements view (Met / Condition / Unknown / Not met with evidence), draft packets with `[NEEDS FIGURE]` gaps, a "Missed & decided" list, and a 120-day timeline. Its data is "as of 2026-10-15".
- ❌ Conditions Check, Draft Checker and Review Gate have no code or screenshots on record. Delete those rows unless a teammate has built them.
- ➕ Demo material that does exist: the Kroger draft (structured version, then Gabe's rewrite). It shows what goes in, what comes out, and the human pass.

### 9. What changed ❌
- ✅ The four fix-plan items and owners match Lab 7 exactly (Charlotte import, Gabe search, Leo labels, Tristan ineligible grants).
- ❌ **None of the four is in the published Runway** (version from Nov 18, checked Nov 28): no import, no "No matches" message, still "Sent", no "Show ineligible" toggle. Lab 7 tested an editable copy, so the fixes may live there. If they shipped, publish that version; if not, say "planned, not shipped".
- ❌ No partner tryout is on record. On Nov 17, Gabe's Lab 7 reflection describes the partner demo as still being prepared.

### 10. Results ❌
- ❌ No measured results are on record for any criterion.
- 🟡 Two can be answered from Lab 7, by observation rather than measurement:
  - **Invented facts:** the Runway leaves figures blank as `[NEEDS FIGURE]` and never made one up in testing.
  - **Ranking failure:** Duke Energy ranked "96 Strong" with two Not met items.
- The plan's own rule applies: "If steps cannot be compared, the result is 'unverified'." Expect most rows to say Unverified, and say so out loud.

### 11. Risks 🟡
- ✅ The technical and adoption risks are sourced from Lab 7 (Duke ranking, Keidanren shown as appliable, no import, jargon).
- ✅ The ethical risks are sourced from Clay's quote on AI policies, T8 (Caroline's AI-sounding sentences) and T9 (NIH NOT-OD-25-132).
- ➕ Plan T12 names two more blocking risks: **an exposed API key** and **prohibited community personal data**.
- 🟡 The only audit on record is the **Wrong Dependencies Audit** (Nov 4). It is a planning audit, not an ethics review. Its main findings: 13 dependency problems; "the pilot (T13) can't safely start under its current dependencies"; and T6 and T10 "depend on work no task builds". Use those for the audit part of the box. The group ethical review still has to come from the team.

### 12. Recommendation ❌
- ❌ Nothing on record. A draft the evidence would support: *Use the Runway's requirements view to shortlist grants, on condition that a person opens and checks every "Strong" grant before applying.* The owner is still open: Charlotte is our point of contact, and plan T15 needs "a named IDEAS owner".

### 13. Handoff ✅
- ✅ "To keep it running" matches T15: owner, accounts, key rotated, guide, failure-contact path. Add: JayBird walks through the guide.
- ✅ "Not built" matches the audit cuts (T10 reviewer edits, T11 outcome insights) and the post-handoff list (Gmail delivery, reminders).
- ✅ "Build next" matches the post-handoff list (Grant Finder, reminders) plus the Lab 7 import fix.
- ❌ No handoff guide exists in `deliverables/handoff/` yet.

### 14. SDG alignment 🟡
- ❌ No IDEAS SDG mapping is on record. Gabe's Lab 2 SDG work was about Mills Gallery, not IDEAS.
- 🟡 SDG 13.3, 11.7 and 17.17 are reasonable, but the grants actually drafted point more directly to **SDG 2 (Zero Hunger, target 2.1)** and **SDG 12 (target 12.3, food waste)**, through the Kroger Zero Hunger | Zero Waste draft for Fleet Farming. SDG 11.7 fits the Rain Gardens draft.
- ✅ The honest framing on the slide holds: the tool helps IDEAS win funding and doesn't deliver outcomes itself, so the link is indirect.

## Ask teammates for

1. The October proposal (criteria and timeline as written).
2. Any partner tryout notes or emails (Charlotte is the point of contact).
3. The group ethical review.
4. Whether any Streamlit code exists, and where.
5. Whether the Lab 7 fixes shipped in another copy of the Runway.

## Files added to the repo on 2026-11-28

- `docs/plan/2026-11-03-ai-grant-agent-project-plan.md`: the Nov 3 post-audit plan (snapshot of the Claude Doc)
- `docs/plan/2026-11-04-wrong-dependencies-audit.html`: the dependency audit
- `docs/team/team-working-agreement.md`: Team Working Agreement (Drive)
- `discovery/findings/lab4-workflow-map-gabe.md`: Lab 4 workflow notes (Drive)
- `lab7-gabe-cioffi/lab7-reflection-gabe-cioffi.md`: Lab 7 reflection (Drive)
- `src/grant-runway/`: Grant Runway snapshot and README
- `deliverables/grant-drafts/`: the Kroger draft in two versions, plus an index of the six grant-draft docs
- `deliverables/presentation/`: this file and the deck link
