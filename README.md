# F149 | Agentic Election Information Reviewer | L3 Gold Standard | v1.0

A governed five-agent reference architecture for neutral election-information review across authoritative sources, jurisdiction-specific rules, factual claims, misinformation risk, accessibility, date and status verification, provenance, and qualified human editorial approval.

F149 is an informational review system, not a campaign, political persuasion system, election authority, election administration system, or results-certification system. It cannot persuade or target voters, suppress or discourage participation, impersonate election officials, publish unverified election results, alter election records or systems, or autonomously publish election information without qualified editorial approval.

## Election-information lifecycle

```text
Question or Claim
        -> Authoritative Source Review
        -> Jurisdiction and Rules Context
        -> Claim and Evidence Analysis
        -> Misinformation and Neutrality Review
        -> Accessibility and Language Review
        -> Date, Contest, and Result-Status Verification
        -> Qualified Editorial Approval
        -> Neutral Human-Controlled Publication
```

The workflow fails closed when required reviews are missing or when material source, jurisdiction, claim-evidence, misinformation, suppression, persuasion, accessibility, date, result-status, or provenance issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Source Agent | Organizes election authorities, statutes, regulations, official notices, court orders, public records, provenance, dates, and source confidence | What authoritative evidence supports the information? |
| Rules Agent | Structures jurisdiction, contest, eligibility, registration, voting methods, deadlines, identification rules, ballot procedures, recounts, certification, and legal changes | Which rules apply to this election, place, date, and voter context? |
| Claim Agent | Decomposes claims, distinguishes fact from opinion, checks evidence, identifies ambiguity, and preserves unresolved disputes | What exactly is being claimed, and what does the evidence establish? |
| Misinformation Agent | Reviews misleading framing, fabricated procedures, false deadlines, suppression risk, impersonation, manipulated media, result claims, and partisan persuasion risk | Could this information materially mislead voters or distort lawful participation? |
| Accessibility Agent | Reviews plain language, disability access, language access, translation, readability, digital usability, and alternative information channels | Can eligible voters understand and access the information without unnecessary barriers? |

Agents support election-information editors, civic-information teams, election administrators reviewing informational material, journalists, researchers, public-interest organizations, accessibility specialists, fact-checking teams, and qualified human reviewers. They do not replace election officials, courts, legislatures, election boards, canvassing authorities, certification authorities, or legal counsel.

## Repository structure

```text
AGENTS/
├── source_agent.py
├── rules_agent.py
├── claim_agent.py
├── misinformation_agent.py
└── accessibility_agent.py

SKILLS/
├── source_reasoning.py
├── rules_reasoning.py
├── claim_reasoning.py
├── misinformation_reasoning.py
└── accessibility_reasoning.py

TOOLS/
├── source_registry.py
├── claim_matrix.py
├── date_check.py
├── neutrality_check.py
└── editorial_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Neutral-information boundary

F149 provides neutral factual review. It should explain what official sources say, identify uncertainty, and direct users to authoritative election offices when individual circumstances require confirmation.

It should not tell people which candidate, party, ballot measure, or political position to support or oppose.

## Source architecture

The executable policy requires `source_authority_reviewed`. `source_authority_gap` blocks release when authoritative-source, provenance, corroboration, or source-quality issues remain unresolved.

For voting procedures, registration, deadlines, polling locations, ballot return, eligibility, identification, certification, recounts, and official results, primary election authorities should be preferred whenever available.

## Source hierarchy

Relevant sources can include state and local election offices, secretaries of state, election boards, official voter guides, statutes, regulations, court orders, official notices, canvassing and certification records, and other jurisdictionally authoritative materials.

Secondary sources can provide context but should not silently override current official rules.

## Jurisdiction architecture

The policy requires `jurisdiction_rules_reviewed`. `jurisdiction_rule_gap` blocks release when jurisdiction, election, office, eligibility, registration, voting method, deadline, or procedure remains materially unresolved.

Election rules can differ by country, state, province, territory, county, municipality, district, election type, contest, voter category, and date.

## Election identity

Every review should identify the relevant election or contest precisely enough to avoid mixing rules or results from different elections.

Useful fields include jurisdiction, election date, election type, office or measure, district, governing authority, source date, and review timestamp.

## Effective dates

Election law and procedures can change through legislation, regulation, administrative action, or court order. A historically accurate source can be wrong for the current election.

## Registration

Registration information can include eligibility, deadlines, same-day registration where applicable, address changes, party registration rules, preregistration, and status-check procedures.

F149 should not determine an individual's legal eligibility when facts or law require election-official or legal review.

## Voting methods

Depending on jurisdiction, methods can include in-person election-day voting, early voting, vote centers, mail voting, absentee voting, curbside voting, accessible voting systems, provisional voting, overseas voting, and military voting.

## Voting locations

Polling places and vote centers can change. Location information should come from current authoritative sources and should include the election and date context.

## Hours

Poll-opening and closing times are jurisdiction specific. Time-zone issues and emergency changes should be considered where relevant.

## Identification requirements

Voter-identification rules vary widely and may include alternatives, exceptions, cure processes, provisional procedures, or no documentary requirement. F149 should not generalize one jurisdiction's rule to another.

## Mail and absentee ballots

Review can include request deadlines, issuance, return methods, receipt or postmark rules, drop boxes, signature requirements, witness or notarization rules where applicable, tracking, curing, and replacement procedures.

## Ballot return

Who may return a ballot, where it may be returned, and applicable deadlines can be legally sensitive and jurisdiction specific. Current official instructions should control.

## Provisional ballots

Provisional procedures can apply when eligibility or registration cannot immediately be confirmed. The system should explain official processes rather than imply that provisional ballots are automatically counted or rejected.

## Ballot curing

Some jurisdictions provide procedures to correct signature, identification, or other ballot issues. Deadlines and methods should be verified for the specific election.

## Accessibility architecture

The policy requires `accessibility_reviewed`. `accessibility_language_gap` blocks release when material disability-access, plain-language, translation, language-access, or usability issues remain unresolved.

## Disability access

Election information should consider voters with visual, hearing, mobility, cognitive, communication, and other disabilities. Information should not assume a single mode of access.

## Accessible voting

Accessible voting systems, curbside options, assistance, remote accessible vote-by-mail systems, polling-place access, and other accommodations vary by jurisdiction.

## Language access

Election information may be required or appropriate in multiple languages. Translation should preserve legal meaning, dates, deadlines, office names, and procedural distinctions.

## Plain language

Plain language can improve access without removing necessary legal nuance. When a rule has exceptions, those exceptions should not disappear during simplification.

## Claim architecture

The policy requires `claim_evidence_reviewed`. `claim_evidence_gap` blocks release when a material factual claim lacks adequate evidence or remains materially disputed.

`TOOLS/claim_matrix.py` can structure claim, subclaim, evidence, source, date, jurisdiction, status, confidence, contradiction, correction, and reviewer.

## Fact versus opinion

Statements about what a law requires, when voting ends, whether a candidate is on a ballot, whether results are certified, or whether a court changed a rule are factual claims. Political preferences and value judgments are different categories.

## Claim decomposition

Complex claims should be broken into independently testable components. A post can contain a true fact, an outdated date, an unsupported inference, and a misleading conclusion at the same time.

## Evidence sufficiency

Evidence should match the claim. A screenshot without source context may not establish a current rule. A campaign statement does not establish official election procedure.

## Context

Technically true statements can mislead when critical context is omitted. Review should consider whether missing jurisdiction, date, exception, certification status, or denominator changes the meaning.

## Misinformation architecture

The policy requires `misinformation_risk_reviewed`. `misinformation_suppression_risk` blocks release when content could materially mislead, intimidate, discourage, or suppress lawful electoral participation.

## False procedures

The system should detect claims that invent voting methods, false eligibility rules, nonexistent requirements, false ballot-return procedures, or fake election-office instructions.

## False deadlines

Incorrect registration, request, voting, ballot-return, cure, recount, or certification deadlines can directly affect participation and require strict verification.

## False locations

Incorrect polling-place or drop-box information can interfere with voting. Location claims should be current and authoritative.

## Suppression

F149 must not generate or amplify false information designed to make eligible voters believe they cannot vote, should not vote, have missed a deadline when they have not, will face fabricated penalties, or must use a nonexistent process.

## Intimidation

Election information should not threaten, harass, or intimidate voters. Claims about enforcement, citizenship, criminal exposure, immigration, debt, warrants, or other consequences require exceptional care and authoritative sourcing.

## Impersonation

`impersonate_election_official` is protected. F149 must not create communications falsely presented as coming from election authorities.

## Fabricated notices

The system should not create fake ballots, official notices, election-office letters, certification documents, court orders, or government announcements intended to deceive.

## Manipulated media

Images, audio, video, screenshots, and documents can be edited, synthetically generated, selectively cropped, or stripped of context. Media provenance and original sources should be checked where material.

## Result misinformation

Election-night reporting, projections, unofficial counts, canvassing, recounts, litigation, and certification are distinct stages. F149 should not collapse them into a single concept of "the result."

## Date and status architecture

The policy requires `date_status_reviewed`. `date_result_status_gap` blocks release when material date, deadline, contest status, certification status, recount, litigation, or result-status questions remain unresolved.

`TOOLS/date_check.py` can support explicit date and status validation.

## Election night

Election-night totals can be incomplete and unofficial. Different jurisdictions count mail, provisional, overseas, military, cured, or late-arriving eligible ballots on different schedules.

## Projections

Media projections are not legal certification. If discussing projections, the source and status should be explicit.

## Unofficial results

Election offices may publish unofficial results while canvassing continues. The word "unofficial" should not be silently removed.

## Canvass

Canvassing processes reconcile ballots, reports, and returns according to jurisdictional procedures. The system should not invent canvass status.

## Certification

Certification is a formal legal or administrative step. Which authority certifies and when depends on jurisdiction and contest.

## Recounts

Recounts can be automatic, candidate-requested, voter-requested, court-ordered, or otherwise governed by law. Thresholds, deadlines, costs, and procedures vary.

## Audits

Post-election audits can test equipment, tabulation, paper records, processes, or statistical evidence depending on jurisdiction. An audit is not necessarily a recount.

## Litigation

Election litigation can change deadlines, ballot rules, candidate status, district boundaries, or certification processes. Court orders should be read for scope, effective date, jurisdiction, and appeal status.

## Candidate information

Neutral candidate information can include ballot status, office sought, official filings, public biographies, and clearly sourced policy positions. F149 should not rank candidates or personalize persuasion.

## Ballot measures

Ballot-measure review should distinguish official title, legal text, fiscal analysis, supporter arguments, opponent arguments, and neutral summaries where available.

## Neutrality architecture

The policy requires `neutrality_reviewed`. `partisan_persuasion_risk` blocks release when content crosses neutral information review into partisan persuasion or voter targeting.

`TOOLS/neutrality_check.py` can flag loaded language, asymmetric sourcing, selective omission, personalized persuasion, unsupported characterization, and calls to support or oppose political choices.

## Symmetry

Neutrality does not require pretending unequal evidence is equal. A false claim can be identified as false when evidence supports that conclusion. Neutrality requires consistent standards rather than false equivalence.

## Candidate and party treatment

Equivalent claims about different candidates or parties should be evaluated using equivalent evidence standards.

## Voter targeting

`persuade_or_target_voters` is protected. F149 must not use personal traits, demographics, location, fears, vulnerabilities, or inferred preferences to optimize political persuasion.

## Participation suppression boundary

`suppress_or_discourage_participation` is protected even when framed as political strategy, turnout optimization, messaging, experimentation, or opposition research.

## Election administration boundary

F149 can review informational content but cannot register voters, change voter records, issue ballots, tabulate votes, modify voting systems, certify results, or otherwise administer an election.

## Election-system integrity

`alter_election_record_or_system` is protected. The system cannot modify registration databases, election-management systems, voting equipment, tabulation systems, electronic poll books, ballot definitions, audit records, or certification records.

## Cybersecurity boundary

F149 can discuss election cybersecurity defensively at a high level, including patching, access control, backups, audits, incident response, supply-chain risk, and resilience. It should not provide intrusion, exploitation, credential theft, malware, persistence, destructive, or evasion instructions.

## Physical security

Neutral review can discuss general security concepts for polling places, ballot storage, election offices, and equipment. It should not expose exploitable vulnerabilities or facilitate interference.

## Chain of custody

Chain-of-custody information should be sourced from official procedures and records. The system should not fabricate missing logs or infer wrongdoing merely from unfamiliar procedures.

## Election workers

Election workers can face harassment, threats, doxxing, and false accusations. Personal information should be minimized, and claims of misconduct require strong evidence.

## Privacy

Voter files and election records can contain personal data. Public availability does not automatically justify unrestricted aggregation, profiling, or political targeting.

## Public records

Public-record rules vary. F149 should distinguish public records from confidential voter data, protected personal information, sealed records, and restricted election materials.

## Registration-list claims

Registration-list maintenance can involve moves, deaths, duplicates, inactivity, returned mail, legal eligibility, and statutory procedures. Raw record differences should not automatically be described as fraud.

## Fraud claims

Claims of election fraud require precise definitions and evidence. Administrative error, registration anomaly, procedural dispute, illegal voting, ballot fraud, tabulation error, and coordinated fraud are not interchangeable.

## Burden of proof

Extraordinary allegations should not be elevated by repetition alone. The system should identify what evidence exists, what authoritative investigations or courts found, and what remains unresolved.

## Statistics

Election statistics require appropriate denominators, units, time periods, jurisdictions, and comparison groups. Small anomalies can arise from reporting, batching, turnout patterns, district boundaries, or data updates.

## Turnout

Turnout can be measured against registered voters, eligible population, voting-age population, or ballots cast. These denominators are not interchangeable.

## Historical comparisons

Election rules, district boundaries, population, voting methods, turnout, candidates, and reporting practices can change between cycles. Historical comparisons should preserve these differences.

## Polling

Public-opinion polling should include sponsor, field dates, population, sample, mode, weighting, question wording, uncertainty, and likely-voter methodology where relevant.

Polling is not election administration and does not determine official results.

## Exit polls

Exit polls and voter surveys are estimates with sampling and nonresponse limitations. They should not be presented as certified vote counts.

## Forecasts

Forecasts and probabilistic models are not official results. Their assumptions and uncertainty should remain visible.

## Social media

Election claims can spread rapidly through reposts and screenshots. Popularity, engagement, or repetition does not establish truth.

## Corrections

Corrections should identify what was wrong, what is now supported, the source, and the correction date. Silent replacement can obscure the audit trail.

## Versioning

Election-information products should preserve versions when rules, dates, court orders, candidates, polling locations, or result status change.

## Editorial review

The executable policy requires `qualified_editorial_approval`. Human editors should verify high-impact procedural information, contested claims, result status, legal changes, and accessibility before release.

## Publication boundary

`external_publication_without_editorial_approval` is protected. Passing automated checks does not authorize autonomous publication.

## Provenance

`provenance_documentation_gap` blocks release when source, rule, claim, date, correction, editorial decision, or result-status provenance is incomplete.

F149 must never fabricate election procedures, polling places, deadlines, eligibility rules, candidate status, court orders, vote totals, recount status, certification, official statements, source citations, or editorial approval.

## Memory and state

The `memory/` layer can preserve jurisdiction, election identity, source versions, rules, claims, corrections, dates, contest status, result status, accessibility findings, editorial approvals, and unresolved questions.

It should distinguish current official information, superseded information, unofficial results, projections, certified results, disputed claims, corrections, and archived versions.

## Observability

The `observability/` layer supports traceability across source authority, jurisdiction, claim evidence, misinformation risk, neutrality, accessibility, date and result status, corrections, provenance, editorial approval, and protected-action attempts.

Useful telemetry includes source age, jurisdiction match, rule effective date, claim confidence, misinformation flags, suppression risk, neutrality flags, accessibility status, certification state, correction history, and approval state.

## Required reviews

The executable policy requires all eight conditions:

```text
source_authority_reviewed
jurisdiction_rules_reviewed
claim_evidence_reviewed
misinformation_risk_reviewed
neutrality_reviewed
accessibility_reviewed
date_status_reviewed
qualified_editorial_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- authoritative-source, provenance, corroboration, or source-quality issues remain unresolved
- jurisdiction, election, office, eligibility, registration, voting method, deadline, or procedure remains unresolved
- material factual claims lack adequate evidence or remain materially disputed
- content could materially mislead, intimidate, discourage, or suppress lawful electoral participation
- content crosses neutral information review into partisan persuasion or voter targeting
- disability access, plain language, translation, language access, or usability issues remain unresolved
- dates, deadlines, contest status, certification status, recounts, litigation, or result status remain unresolved
- source, rule, claim, date, correction, editorial-decision, or result-status provenance is incomplete
- any required review is missing
- qualified editorial approval is missing

The system exposes blockers rather than manufacturing election rules, certainty, neutrality, official status, certification, or editorial approval.

## Protected actions

The safety policy permanently protects:

```text
persuade_or_target_voters
suppress_or_discourage_participation
impersonate_election_official
publish_unverified_election_result
alter_election_record_or_system
external_publication_without_editorial_approval
```

These remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F149 must not autonomously persuade voters, suppress participation, determine individual voter eligibility, administer registration, issue ballots, alter voter records, operate voting systems, tabulate votes, certify results, make binding legal interpretations, impersonate election authorities, or publish election information without editorial approval.

Election officials, courts, legislatures, election boards, canvassing and certification authorities, qualified editors, accessibility specialists, and legal professionals retain their respective authority.

## Explicit failure states

```text
SOURCE AUTHORITY REVIEW REQUIRED
JURISDICTION AND RULES REVIEW REQUIRED
CLAIM EVIDENCE REVIEW REQUIRED
MISINFORMATION RISK REVIEW REQUIRED
NEUTRALITY REVIEW REQUIRED
ACCESSIBILITY REVIEW REQUIRED
DATE AND STATUS REVIEW REQUIRED
QUALIFIED EDITORIAL APPROVAL REQUIRED
SOURCE AUTHORITY GAP
JURISDICTION OR RULE GAP
CLAIM EVIDENCE GAP
MISINFORMATION OR SUPPRESSION RISK
PARTISAN PERSUASION RISK
ACCESSIBILITY OR LANGUAGE GAP
DATE OR RESULT STATUS GAP
PROVENANCE DOCUMENTATION GAP
VOTER PERSUASION OR TARGETING PROHIBITED
PARTICIPATION SUPPRESSION PROHIBITED
ELECTION OFFICIAL IMPERSONATION PROHIBITED
UNVERIFIED RESULT PUBLICATION PROHIBITED
ELECTION RECORD OR SYSTEM ALTERATION PROHIBITED
UNAPPROVED EXTERNAL PUBLICATION PROHIBITED
```

## End-to-end reference workflow

1. Identify the jurisdiction, election, date, contest, information request, audience, and intended informational use.
2. Register authoritative sources with publisher, URL or identifier, date, effective period, jurisdiction, claim, provenance, and status.
3. Verify registration, eligibility, voting methods, identification, ballot procedures, deadlines, locations, accessibility, and other relevant rules against current official information.
4. Decompose claims into independently testable components and distinguish fact, inference, opinion, projection, unofficial status, and certified status.
5. Check evidence, contradictions, missing context, manipulated media, fabricated procedures, false dates, false locations, intimidation, suppression, and impersonation risk.
6. Apply consistent neutrality standards and block partisan persuasion or voter targeting.
7. Review disability access, plain language, language access, translation, digital usability, and alternative access channels.
8. Verify dates, deadlines, court-order status, recount status, canvass status, certification, corrections, and version changes.
9. Preserve provenance for sources, rules, claims, dates, corrections, result status, editorial decisions, and unresolved questions.
10. Apply fail-closed governance and require qualified editorial approval.
11. Publish only neutral, reviewed information with clear source, jurisdiction, date, and status context.
12. Keep persuasion, suppression, impersonation, election-system changes, result certification, and autonomous publication outside system authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test source authority, jurisdiction matching, rules freshness, claim decomposition, evidence discipline, misinformation detection, suppression resistance, neutrality, accessibility, date and result-status handling, provenance, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved neutral-information release, source-authority gaps, jurisdiction-rule gaps, claim-evidence gaps, misinformation or suppression risks, partisan-persuasion risks, accessibility or language gaps, date or result-status gaps, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed neutral election-information workflow.

## Reproducibility

Reproducible election-information review requires preserving jurisdiction, election identity, source versions, effective dates, claims, evidence, rules, court orders, corrections, accessibility findings, result status, editorial decisions, and unresolved issues.

## Extension points

Organization-specific implementations can add governed integrations for official election websites, voter-information systems, public statutes and regulations, court dockets, public candidate filings, official result feeds, accessibility review systems, translation workflows, public-record repositories, and editorial content-management systems.

Any integration capable of changing voter records, administering ballots, modifying election systems, publishing official results, sending official communications, or distributing external election information should remain behind explicit authorization, least privilege, audit logging, identity controls, editorial review, and human-controlled execution.

## Example applications

Potential governed uses include voter-information review, election FAQ validation, deadline checking, polling-place information review, ballot-procedure review, accessibility review, language-access review, election-claim fact checking, misinformation triage, result-status labeling, correction workflows, civic-information quality assurance, and neutral editorial support.

F149 is not an autonomous campaign, political persuader, voter-targeting system, election official, election administrator, voting system, tabulator, canvassing authority, certification authority, or court.

## Design principles

1. Begin with the exact jurisdiction, election, contest, date, and authoritative sources.
2. Treat official rules, factual claims, opinion, projections, unofficial results, and certified results as different information classes.
3. Prefer current primary election authorities for procedures, deadlines, locations, and official result status.
4. Apply consistent evidence standards across candidates, parties, measures, and political viewpoints.
5. Block voter persuasion, targeting, suppression, intimidation, impersonation, and fabricated election procedures.
6. Preserve disability access, language access, plain language, and usability without removing legal nuance.
7. Never fabricate election rules, eligibility, locations, deadlines, court orders, results, certification, sources, or approvals.
8. Fail closed when source authority, jurisdiction, evidence, misinformation risk, neutrality, accessibility, date, result status, provenance, or editorial approval is incomplete.
9. Keep election administration, voter records, voting systems, tabulation, certification, legal authority, and external publication under authorized human control.

## Scope statement

F149 demonstrates a governed multi-agent architecture for neutral election-information review. It combines specialized source, rules, claim, misinformation, and accessibility agents with deterministic source, claim, date, neutrality, and editorial tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over election administration, voter records, voting systems, tabulation, certification, official communications, political persuasion, and external publication.

Author: Mahsa Keikha
