---
title: Doc Health
summary: An application that reviews a documentation library with AI, ranks guides by urgency, and supports each finding with a quotation.
purpose: An application that reviews a documentation library with AI, ranks guides by urgency, and supports each finding with a quotation from the text.
facts:
  - label: Role
    value: Design and development
  - label: Users
    value: Writers and documentation managers
  - label: Model
    value: Claude
  - label: Status
    value: In development
note: Developed at Amazon. This page describes the version now being completed. Internal systems and results are omitted, and the guides in the illustration are fictional.
---

## Background

AI has increased the volume of documentation that teams produce. Volume makes review harder: a guide can read well and still contain a step that cannot be followed, sections that contradict each other, or terms that are never defined.

The first version of this tool was a VS Code extension that scored one draft at a time. It helped individual writers but did not show a team which published guides needed work. Doc Health extends the review to the full library.

## Interface

Doc Health presents one page per documentation library. Each guide has one of three statuses: **At risk**, **Needs attention**, or **Healthy**. The most urgent guides appear first, each with its most important finding.

A guide's page lists its findings. Each finding includes the quoted text, an explanation, and a suggested correction. Writers can request a proposed edit and copy it. Doc Health does not modify source files.

Writers can also record whether a finding was correct. The responses measure accuracy for each type of check, and checks that fall below the required accuracy are disabled.

## Review process

1. Doc Health identifies guides that have changed, or whose source documents have changed, since the last review.
2. An AI reviewer evaluates each guide in nine areas, such as whether its procedures can be followed.
3. The application verifies that every quotation appears in the guide and rejects responses that fail this test.
4. A second, independent AI call confirms, revises, or rejects each finding.
5. A scoring component converts the remaining findings into a status.

## Design principles

| Principle | Implementation |
|---|---|
| Findings are advisory | The page states that AI produced the results. Findings never block publication. |
| Evidence is separate from scoring | Each review is stored as a permanent record. Scoring rules are versioned and can be reapplied to past reviews without new AI calls. |
| Changes must be meaningful | AI results vary between runs, so a guide is reported as worse only if its text has also changed. |
| Incomplete reviews are disclosed | A guide that could not be reviewed is labeled "Not scanned", with the reason. |
| Results lead to action | The page identifies who last changed a guide and counts the findings that have been corrected. |

## Measures of success

Three measures show whether Doc Health is accurate, consistent, and useful.

| Question | Measure |
|---|---|
| Are the findings correct? | The share of findings that writers mark as correct, for each type of check |
| Are the results consistent? | The number of guides whose status changes when the same text is reviewed again |
| Do the findings lead to improvements? | The number of findings corrected since the previous review |

Changes to the AI reviewer are tested against findings that writers have already assessed. This page defines the measures and does not report results.

## Scope

The following features were considered and excluded:

- Rankings of individual writers
- Document age as a measure of quality
- Rule-based style and link checks, which other tools provide
- Automatic edits to source files
- Automatic tickets for every finding

A numeric score is calculated but not displayed. It will appear only after testing shows that repeated reviews of the same text produce consistent results.
