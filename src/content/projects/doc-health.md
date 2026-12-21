---
title: Doc Health
summary: An app that uses AI to review a team's guides, shows which ones need attention, and backs every finding with an exact quote.
purpose: I built Doc Health so that a team can see which of its guides will trip up a reader, and what to fix first.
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

AI has made it easy to produce more documentation. It hasn't made it easier to know whether that documentation is right. A guide can read smoothly and still contain a step nobody can follow, two sections that disagree, or a term it never explains.

I first built a VS Code extension that scored one draft at a time. A score told a writer how a draft was doing. It didn't tell a team which of its published guides needed work, or why. Doc Health is the answer to that second question.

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

## Decisions that shaped it

### It gives advice and never blocks anyone

AI findings can be wrong. Doc Health says on the page that an AI wrote the results, and it can't stop anyone from publishing.

### It separates the evidence from the verdict

Each review is saved as a record that never changes. A separate, versioned scorer reads that record and sets the status. If I improve the scoring, I can apply it to old reviews without paying for new AI calls, and I can trace why a status moved.

### It doesn't overreact to noise

Two AI reviews of the same text can differ. Doc Health says a guide "got worse" only when the guide's text has changed too. The numeric score stays hidden until testing shows that it holds steady.

### It says when it doesn't know

If a review doesn't finish, the guide reads "Not scanned", with the reason in a plain sentence. A failed review never appears as a zero or as a healthy result.

### It helps people act

A dashboard that nobody visits fixes nothing. Doc Health is built around a short loop: show who last changed the guide, make the fix easy to copy, and count the findings that were fixed.

## What I left out

- **Leaderboards.** Ranking writers would punish the people who take on the hardest guides.
- **Document age as a measure of quality.** An old guide can be correct, and a new one can be wrong.
- **Fixed style and link checks.** Other tools already do this well and can run beside Doc Health.
- **Automatic edits.** A person who knows the product should approve every change.
- **A ticket for every finding.** A long queue of small tasks hides the important ones.

## What this work involved

Doc Health started as a writing problem and became a product. I researched how similar tools are designed and run, chose what to build, wrote the reviewer's instructions and the interface text, and set up the tests that decide when a result is reliable enough to show.
