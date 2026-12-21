---
title: "Doc Health: social media post"
summary: A short, public explanation of an internal AI review tool and the decisions behind it.
docType: Social media post
audience: Hiring managers, content leads, and writing teams
purpose: Explains an internal AI review tool, and the decisions behind it, to readers outside the company.
note: This is a portfolio writing sample based on an internal documentation tool I built. It leaves out internal systems and results.
highlights:
  - Explains a specialized tool without assuming the reader knows the field
  - "Gives the reasons behind the design: evidence for each finding, a second check, and advisory results"
  - Presents AI as a review aid and leaves the decision to a person
pdf: ai-documentation-quality-scoring-tool-social-post.pdf
order: 4
---

AI helps teams write more documentation, which leaves more of it to review.

While working as a technical writer at Amazon, I built a tool to support that review.

The first version was a VS Code extension that scored one draft at a time. It was useful, but a score didn't show a team which published guides needed work, or what to do next.

The current version, Doc Health, reads a team's guides and gives each one a status in plain words: At risk, Needs attention, or Healthy. The most urgent guides come first. Each finding shows the exact text, what's wrong, and a suggested fix.

Three decisions guide the design:

- **Every finding includes a quote.** If the quoted text isn't in the guide, the finding is rejected.
- **Every finding is checked again.** A separate AI call rereads the guide and can revise or reject the finding.
- **The results are advisory.** Doc Health never edits a guide or stops anyone from publishing.

A person reviews the findings and decides what to change.
