---
title: Doc Health
summary: An app that uses AI to review a team's guides, show which ones need attention, and support each finding with an exact quote.
purpose: I built Doc Health to show a team which of its guides need attention and what to fix first.
facts:
  - label: My role
    value: Designer and builder
  - label: Made for
    value: Writers and the managers of documentation teams
  - label: Reviewer
    value: Claude, with fixed instructions and no access to tools
  - label: Status
    value: In development
note: I built this tool while working at Amazon. This page describes the version I'm finishing now. It leaves out internal systems and results, and the guides in the illustration are made up.
---

## The problem

AI helps teams produce more documentation, which leaves more of it to review. A well-written guide can still contain an unclear step, two sections that disagree, or an undefined term.

I first built a VS Code extension that scored one draft at a time. The score helped a writer assess a draft, but it didn't show a team which published guides needed work, or why. Doc Health provides that view.

## What a team sees

Doc Health opens on one page in a browser. Each guide has a status in words: **At risk**, **Needs attention**, or **Healthy**. The most urgent guides come first, and each row names the one finding to look at first.

A guide's own page lists its findings. Each one shows the quoted text, what's wrong, and a suggested fix. The writer can open a working session on a finding, get an edit to copy, and decide whether to use it. Doc Health never changes a guide itself.

Writers can also answer "Was this right?" for a finding. Their answers show how accurate the reviewer is for each kind of problem. If one kind of check isn't accurate enough, I can turn it off.

## How a review works

1. Doc Health checks whether a guide, or a source it must match, has changed. If nothing has changed, the last result stands.
2. An AI reviewer reads the guide against nine areas, such as whether a procedure can be followed.
3. The reviewer must support each finding with an exact quote. The code rejects an answer if its quote isn't in the guide.
4. A second, separate AI call rereads the guide and confirms, revises, or rejects each finding.
5. A scorer turns the findings that remain into a status.

Each guide can be linked to its sources of truth: the documents or code files it must match. When a source changes, Doc Health checks the guide again, even if the guide's own text is the same.

## Design decisions

### Results are advisory

AI findings can be wrong. Doc Health states on the page that an AI wrote the results, and it can't stop anyone from publishing.

### Evidence is separate from scoring

Each review is saved as a record that never changes. A separate, versioned scorer reads that record and sets the status. If I improve the scoring, I can apply it to old reviews without paying for new AI calls, and I can trace why a status moved.

### Results account for variation

Two AI reviews of the same text can differ. Doc Health says a guide "got worse" only when the guide's text has changed too. The numeric score stays hidden until testing shows that it holds steady.

### Incomplete reviews are reported

If a review doesn't finish, the guide reads "Not scanned", with the reason in a plain sentence. A failed review never appears as a zero or as a healthy result.

### The design supports follow-through

Doc Health is built around a short loop: show who last changed the guide, make the fix easy to copy, and count the findings that were fixed.

## What I left out

- **Leaderboards.** Rankings would put writers who take on difficult guides at a disadvantage.
- **Document age as a measure of quality.** Age alone doesn't show whether a guide is correct.
- **Fixed style and link checks.** Existing tools do this well and can run alongside Doc Health.
- **Automatic edits.** A person who knows the product should approve every change.
- **A ticket for every finding.** A long queue can obscure the most important work.

## What this work involved

I researched how similar tools are designed and run, chose what to build, wrote the reviewer's instructions and the interface text, and set up the tests that decide when a result is reliable enough to show.
