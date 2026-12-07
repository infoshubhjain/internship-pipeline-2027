# Outreach Email Templates — Summer 2027 SWE Internships

Structure, not scripts. Every email must be rewritten around a *real* company-specific
observation and a *real* project connection. See `candidate_profile.md` for what may
be claimed and `project_industry_mapping.md` for which project fits which company.

## Universal rules

- 90–140 words for cold emails. Greeting → specific observation → who I am → one
  project tied to their work → clear ask → easy CTA → signature.
- No "I hope this email finds you well." No em dashes. No buzzword stuffing.
- Never fabricate a shared connection, never claim to have used their product unless
  true, never exaggerate.
- Signature block:

  ```
  Best,
  Shubh Jain
  CS, UIUC (expected May 2028)
  Portfolio: https://infoshubhjain.github.io/
  GitHub: https://github.com/infoshubhjain
  ```

- Ask: "Are you considering Summer 2027 software engineering interns?" For companies
  with no posting: "Would there be room on the engineering team for a Summer 2027
  intern?"

## Template A — Early-stage founder / CTO

Subject patterns: tie to something they built or wrote.
- "Your [specific product feature] and a Summer 2027 internship"
- "[Specific technical observation] — internship inquiry"

Body shape:
1. One sentence showing I understood something specific they built/wrote (cite the
   source in my notes, not in the email).
2. Who I am: CS at UIUC, built [project] which solves [adjacent problem].
3. Why it matters to them: the technical overlap, concretely.
4. Ask: Summer 2027 SWE internship or a conversation with whoever owns hiring.
5. CTA: "Happy to share code or jump on a short call."

## Template B — Engineering manager / hiring manager

Subject: "Summer 2027 SWE internship — [specific skill area]"

Body shape:
1. Reference their team/product area specifically.
2. Lead with the most relevant shipped work (Meter for infra, ScrollEat for
   mobile/full-stack, GroundWorks for AI).
3. Mention availability: Summer 2027, on-site/hybrid/remote flexibility, CPT/OPT
   authorized (mention only if the posting raises work-auth questions; otherwise let
   them ask).
4. Ask whether the team is hiring interns and offer to apply formally.

## Template C — Technical recruiter / university recruiter

Subject: "UIUC CS student — Summer 2027 SWE internship inquiry"

Body shape:
1. Direct: I'm a UIUC CS student (3.83 GPA, James Scholar) applying/inquiring about
   Summer 2027 SWE internships.
2. If a posting exists: reference the exact role title and link, attach/mention
   resume availability.
3. 2–3 bullets max on fit; offer resume + transcript.
4. Ask for the right application channel or recruiter contact.

## Template D — UIUC alumni

Subject: "UIUC CS '28 — Summer 2027 internship inquiry" or reference their work.

Body shape:
1. Genuine UIUC connection (same major, same campus orgs like SIGMobile/CS124 if
   relevant to them).
2. Brief fit statement; do not overplay the alma mater.
3. Ask about internships or referral to the right person.

## Template E — AI / eval / infra companies

Lead with GroundWorks (agent eval under perturbation, ICLR 2027 submission) or Meter
(LLM spend proxy) depending on whether they are eval-side or infra-side. Emphasize
measurement rigor: "we found a 47% failure rate on perturbed scenarios" type concrete
result, never vague "passionate about AI".

## Subject-line examples (real ones from this repo's drafts)

- "Your Concordance finding and a Summer 2027 internship" (CTGT)
- "GroundWorks and your agent-evals work" (eval companies)
- "Summer 2027 SWE internship — backend + LLM infra" (infra companies)
- "UIUC CS '28 — question about [team name] internships" (recruiters)

## Personalization quality gate (run before an email is "approved")

1. Company observation is real and was actually read (not inferred from the name).
2. Recipient still works there (LinkedIn/current site checked).
3. Project reference is accurate to `candidate_profile.md`.
4. Technical connection is specific to *their* product, not interchangeable.
5. Role-appropriate ask; no fabricated familiarity.
6. 90–140 words; reads like a person wrote it.
7. No em dashes; no "I hope this email finds you well."

If a check fails, rewrite or mark `email_quality_status=draft_needs_review`.
