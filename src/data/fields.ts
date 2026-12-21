// The kinds of work this portfolio speaks to. Each entry becomes a page at
// /fields/<slug>/ that can be sent with an application, plus a row on the home
// page and an entry in llms.txt.
//
// Every `evidence` item must be true of work Zain has done: the resume, a
// writing sample, or Doc Health. `background` states plainly where that
// experience comes from, so no page implies a job Zain hasn't held.

export interface Evidence {
  heading: string;
  text: string;
  link?: { href: string; label: string };
}

export interface Field {
  slug: string;
  title: string;
  /** One sentence for the home page row and the meta description. */
  summary: string;
  /** Role names a recruiter might search for. */
  roles: string[];
  intro: string;
  evidence: Evidence[];
  background: string;
}

const DOC_HEALTH = '/work/doc-health/';
const AUTH = '/work/authenticate-to-the-cove-api/';
const OMS = '/work/cove-commerce-accelerator-for-meridian-oms/';
const SRI = '/work/update-sri-hash-values-cove-cartridge/';
const POST = '/work/ai-documentation-quality-scoring-tool-social-post/';

export const FIELDS: Field[] = [
  {
    slug: 'knowledge-and-content-strategy',
    title: 'Knowledge management and content strategy',
    summary: 'Organizing what a team knows, deciding what to fix first, and keeping it accurate.',
    roles: [
      'Knowledge management',
      'Content strategy',
      'Information architecture',
      'Content governance',
    ],
    intro:
      'I work on whole libraries as well as single pages: how content is organized, who keeps it current, and how a team finds out that something has gone wrong.',
    evidence: [
      {
        heading: 'A health check for a whole library',
        text: 'Doc Health reviews every guide in a library and lists them with the most urgent first, so a team can decide what to fix. It can also check a guide against the documents it must match.',
        link: { href: DOC_HEALTH, label: 'Read the Doc Health case study' },
      },
      {
        heading: 'A platform migration',
        text: "At H2O.ai, I led the move of the company’s documentation platform to Docusaurus and connected publishing to the team’s build pipelines.",
      },
      {
        heading: 'Priorities based on feedback',
        text: 'I analyzed user feedback at H2O.ai to find documentation gaps and set the order for updates. At Amazon, I collect developer feedback that informs documentation strategy.',
      },
      {
        heading: 'Content that AI tools can read',
        text: 'Every writing sample on this site has a plain Markdown copy, and the site publishes a map of its content for AI agents.',
        link: { href: '/llms.txt', label: 'See the content map' },
      },
    ],
    background:
      'My experience is in software and commerce, where I have managed documentation platforms and content for developers and end users.',
  },
  {
    slug: 'ux-writing-and-product-education',
    title: 'UX writing and product education',
    summary: 'Helping people understand a product, in the interface and in the guides around it.',
    roles: ['UX writing', 'Product education', 'Instructional design', 'Content development'],
    intro:
      "I write for someone who is partway through a task and needs the next step. That applies to a status message, a setup screen, and a full guide.",
    evidence: [
      {
        heading: 'Interface text for my own product',
        text: "I wrote Doc Health so that every status and failure has its own plain sentence. When a review doesn’t finish, the page says so and says what happens next.",
        link: { href: DOC_HEALTH, label: 'Read the Doc Health case study' },
      },
      {
        heading: 'UX text review',
        text: 'At H2O.ai, I tested in-product text by using the application, then identified changes that would make it clearer.',
      },
      {
        heading: 'Teaching a task in order',
        text: 'This guide explains each idea just before the reader needs it, then walks through the steps and shows what a correct result looks like.',
        link: { href: AUTH, label: 'Read the authentication guide' },
      },
      {
        heading: 'Mentoring',
        text: 'I mentored junior technical writers at H2O.ai on writing style, tools, and workflows.',
      },
    ],
    background:
      'My teaching experience comes from documentation and mentoring. My interface work comes from reviewing product text and from building Doc Health.',
  },
  {
    slug: 'product-and-project-management',
    title: 'Product and project management',
    summary: 'Working out what to build, coordinating the people involved, and getting it finished.',
    roles: ['Product management', 'Project management'],
    intro:
      'I have taken a tool from a first idea to a working product, and I have coordinated documentation work across writers, engineers, and product managers.',
    evidence: [
      {
        heading: 'Product decisions, with reasons',
        text: 'The Doc Health case study covers who the product is for, what it does, and the features I decided against.',
        link: { href: DOC_HEALTH, label: 'Read the Doc Health case study' },
      },
      {
        heading: 'Leading a migration',
        text: "I led H2O.ai’s documentation platform migration to Docusaurus.",
      },
      {
        heading: 'Running the work week to week',
        text: 'I led weekly stand-ups with the H2O.ai documentation team to set priorities, clear roadblocks, and stay in step with product timelines.',
      },
      {
        heading: 'Launch work across teams',
        text: 'At Amazon, I partner with product managers, engineers, and solutions architects. I create documentation that supports the launch of Amazon Supply Chain Services.',
      },
    ],
    background:
      'I have done this work as a technical writer. My job title has not been product manager or project manager.',
  },
  {
    slug: 'procedures-and-regulated-documentation',
    title: 'Procedures and regulated documentation',
    summary: 'Writing steps people must follow exactly, with a record of what changed and why.',
    roles: [
      'Standard operating procedures (SOPs)',
      'Document control',
      'Medical device and pharmaceutical writing',
      'Defense industry documentation',
      'Paralegal and legal assistant work',
    ],
    intro:
      'In some documents, a missing step or an outdated version has real consequences. My habits suit that work: test the procedure, cite the source, control the version, and record the review.',
    evidence: [
      {
        heading: 'Procedures with exact steps',
        text: 'This security procedure explains why the task matters, then gives numbered steps, exact file locations, and a manual method for when the automatic one is not available.',
        link: { href: SRI, label: 'Read the security procedure' },
      },
      {
        heading: 'Review and approval',
        text: 'At Amazon, I review and approve technical content for accuracy, clarity, and alignment with company standards.',
      },
      {
        heading: 'Records that can be traced',
        text: 'Doc Health keeps an unchanged record of each review: what was found, the exact version of the text, and when it was checked.',
        link: { href: DOC_HEALTH, label: 'Read the Doc Health case study' },
      },
      {
        heading: 'Documents for outside validation',
        text: "I built a pipeline that converted H2O.ai’s documentation to PDF for Dell AI Factory platform validation.",
      },
    ],
    background:
      'My experience is in software and commerce. I would need to learn the rules of a regulated field. I already work with exact procedures, version control, and formal review.',
  },
  {
    slug: 'proposals-policy-and-communications',
    title: 'Proposals, policy, and communications',
    summary: 'Explaining a complex subject to the people who decide, fund, or buy.',
    roles: [
      'Proposal writing and procurement',
      'Grant writing',
      'Public policy',
      'Public governance',
      'Copywriting',
      'Marketing',
    ],
    intro:
      'This writing has to earn a decision from a reader who may not share your background. I make the case in plain language, support each claim, and say what is still uncertain.',
    evidence: [
      {
        heading: 'Helping readers evaluate a solution',
        text: 'This document gives enterprise architects the benefits, use cases, and requirements of an integration before any detail about building it.',
        link: { href: OMS, label: 'Read the integration overview' },
      },
      {
        heading: 'Writing for the public',
        text: 'This short post explains a specialized internal tool, and the choices behind it, to readers outside the company.',
        link: { href: POST, label: 'Read the post' },
      },
      {
        heading: 'Rules for responsible AI use',
        text: 'I set limits on what Doc Health may do: it shows its evidence, says when a check did not finish, and leaves every decision to a person.',
        link: { href: DOC_HEALTH, label: 'Read the Doc Health case study' },
      },
      {
        heading: 'Close reading',
        text: 'I have a B.A. in English Studies in Literature from Northern Illinois University.',
      },
    ],
    background:
      'My professional writing so far has been in technology, for developers, architects, and business users.',
  },
];
