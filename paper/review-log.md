# External review log — five-star experience paper (16 December 2026)

Model-assisted review is disclosed here. Neither external model pushed to GitHub, saw credentials, or received anything beyond a bounded public excerpt (abstract, propositions, validity threats, findings matrix opening, limitations; ~1,653 words). Their outputs are critique inputs, not independent validation and not co-authorship.

## Antigravity (research contribution)

- Route: `agy` 1.5.31 on the VPS, model `claude-sonnet-5-5-low`, effort low, one bounded run (36 s).
- Quota before: Gemini weekly 0% (reset 2026-12-17T06:47Z); Claude/GPT weekly 42% remaining, five-hour 100%.
- Quota after: Claude/GPT weekly 41%, five-hour 97%. Gemini untouched.
- Task: hostile-methodologist research pass — literature-gap scan, five strongest objections, proposition falsifiability audit, e-commerce challenges, one decisive study design. Output 1,698 words (`work/agy-research-output.md` in the working folder; not published).
- Accepted and implemented (after independent bibliographic verification): Kano et al. (1984) asymmetry and Dul (2016) necessary condition analysis added to Section 2.3 and Table 1; Eisenhardt (1989) cited with explicit statement that this study only partly meets that design; explicit failure rules for P1/P2 in Section 3.2; new Section 9.6 preregistered matched-pair predictive study (60–80 organisations, blind coders, independent customer outcomes, NCA/fsQCA, pre-registered kill criteria).
- Accepted in substance, already present: circularity/selection-on-success, single-analyst coding, ceiling effect, part–whole correlations, organiser-reported outcomes — retained and sharpened rather than duplicated.
- Not adopted: suggested exact numeric thresholds (e.g. alpha cut-offs, 20% falsification rule) as fixed values; the paper requires them to be preregistered per study instead of borrowing illustrative numbers.

## Kimi-K3 (peer review)

- Route: Vectide from the VPS, model exactly `kimi-k3`, one bounded pass (~3 min 18 s; prompt 2,883 tokens, completion 5,883 tokens including reasoning; review 1,772 words). Output retained in the working folder (`work/kimi-review-output.md`; not published).
- Recommendation: **major revision**. Core judgement: disclosure does not mitigate predictor–outcome coding entanglement; sample selected on outcome; conjunctivity rests on one outright gate-failure case.
- Accepted and implemented:
  - Abstract verdict arithmetic corrected (1 supported + 8 qualified + 3 unresolved = 12, after P10 downgrade below).
  - "Stress-tests" → "illustrates … against supporting and deviant cases"; gates stated as hypothesised necessary conditions, conjunctivity untested; P1 "predicts" → "hypothesised to coincide with".
  - Headline mean 82.4 explicitly fenced as sample description with no prevalence inference.
  - P10 downgraded from Qualified to **Unresolved** (exemplars score three-plus, not five-star, in the paper's own cast) and proposition reworded accordingly.
  - Predictor–outcome entanglement named as its own validity threat in Section 4.5; proposition verdicts re-labelled as pattern consistency within one coder's reading.
  - "Twelve falsifiable propositions" → "twelve propositions of varying falsifiability" (abstract and contribution claim).
  - E-commerce chapter: provenance tagging (framework-derived / analogised / speculative), explicit non-evidence label plus disconfirming hypothesis for the illustrative before/after scorecard, and falsification criteria required per 30/60/90 step.
  - Missing-literature demands largely already covered in the full text (SERVQUAL, peak–end, experience economy, brand community, social identity, CX journey, delight) because the reviewer saw only an excerpt; Kano/Dul/Eisenhardt were genuine gaps and were added (see Antigravity above). Herzberg two-factor theory noted as adjacent to Kano; not separately cited to avoid reference padding.
- Not adopted: deleting the 82.4 mean entirely (retained with explicit fencing, since tier/profile description needs it); treating equal-weight sensitivity as worthless (retained, already framed as arithmetic robustness of an index, not a finding about customers).

## Standing limits after review

Both reviewers converge on the same binding constraints, which remain true after revision: single-analyst coding with no inter-rater estimate, success-selected cast, one outright gate failure, organiser-reported outcomes, and no intervention evidence. The paper's claims were narrowed to match; the validation programme (especially Section 9.6) is the route to stronger claims.
