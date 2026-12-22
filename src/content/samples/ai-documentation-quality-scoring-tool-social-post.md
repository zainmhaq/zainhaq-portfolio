---
title: "Doc Health: social media post"
summary: A short public summary of an internal AI review tool and its main design decisions.
docType: Social media post
audience: Content leads and documentation teams
purpose: Summarizes an internal AI review tool and its main design decisions for readers outside the company.
note: Based on an internal tool. Internal systems and results are omitted.
pdf: ai-documentation-quality-scoring-tool-social-post.pdf
order: 4
---

At Amazon, I built Doc Health, an application that reviews a documentation library and lists the guides that need work, with the most urgent first.

Each finding quotes the sentence it refers to. If the quotation is not in the guide, the finding is rejected. A second AI call then checks what remains, and can revise or reject it.

Doc Health does not edit guides or block publication. Writers read the findings and decide what to change.

An earlier version scored one draft at a time. Reviewing the full library shows a team where to start.
