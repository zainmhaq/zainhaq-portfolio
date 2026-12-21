---
title: "Doc Health: social media post"
summary: A short, public explanation of an internal AI review tool and the decisions behind it.
docType: Social media post
audience: Hiring managers, content leads, and writing teams
purpose: Explains an internal AI review tool, and the decisions behind it, to readers outside the company.
note: This is a portfolio writing sample based on an internal documentation tool I built. It leaves out internal systems and results.
highlights:
  - Explains a specialized tool without assuming the reader knows the field
  - "Gives the reasons behind the design: evidence for each finding, a second check, and no power to block"
  - Presents AI as a review aid and leaves the decision to a person
pdf: ai-documentation-quality-scoring-tool-social-post.pdf
order: 4
---

AI has made it easier to write more documentation. It hasn't made it easier to know which of it is right.

I kept seeing that problem in review, so I built a tool for it while working as a technical writer at Amazon.

The first version was a VS Code extension that scored one draft at a time. It was useful, but a score didn't tell a team which of its published guides needed work, or what to do next.

So I built Doc Health.

It reads a team's guides and gives each one a status in plain words: At risk, Needs attention, or Healthy. The most urgent guides come first. Each finding shows the exact text, what's wrong, and a suggested fix.

Three decisions matter most to me:

- **Every finding needs a quote.** If the quoted text isn't in the guide, the finding is rejected.
- **Every finding gets a second look.** A separate AI call rereads the guide and can revise or reject what the first one said.
- **It only gives advice.** It never edits a guide, and it never stops anyone from publishing.

AI can read every guide a team has. It still takes a person to decide what's true, what matters, and what to change.
