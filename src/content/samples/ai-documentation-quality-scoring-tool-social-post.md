---
title: "Doc Health: social media post"
summary: A short public summary of an internal AI review tool and its main design decisions.
docType: Social media post
audience: Content leads and documentation teams
purpose: Summarizes an internal AI review tool and its main design decisions for readers outside the company.
note: Based on an internal tool. Internal systems and results are omitted.
highlights:
  - Explains a specialized tool without assuming subject knowledge
  - Limits the message to one problem, one solution, and three design decisions
  - States what the tool does not do
pdf: ai-documentation-quality-scoring-tool-social-post.pdf
order: 4
---

AI helps teams write more documentation, which leaves more of it to review.

At Amazon, I built Doc Health to support that review. It reads a documentation library, gives each guide a status (At risk, Needs attention, or Healthy), and lists the most urgent guides first.

Three design decisions shaped it:

- **Findings include a quotation.** If the quoted text is not in the guide, the finding is rejected.
- **Findings are checked twice.** A second AI call can revise or reject the first result.
- **Findings are advisory.** Doc Health does not edit guides or block publication.

An earlier version scored one draft at a time. Reviewing the full library shows a team where to start.

Writers decide what to change.
