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

AI helps teams write more documentation. Reviewing it all is now the harder problem.

At Amazon, I built Doc Health to address this. It reviews a documentation library, gives each guide a status (At risk, Needs attention, or Healthy), and lists the most urgent guides first.

Three design decisions shaped it:

- **Every finding includes a quotation.** If the quoted text is not in the guide, the finding is rejected.
- **Every finding is reviewed twice.** A second AI call can revise or reject the first result.
- **Every finding is advisory.** Doc Health does not edit guides or block publication.

An earlier version scored one draft at a time. Reviewing the full library shows a team where to start.

The final decision stays with the writer.
