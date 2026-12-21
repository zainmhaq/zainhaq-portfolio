// Areas of work. Each entry becomes a page at /fields/<slug>/, a row on the
// home page, and an entry in llms.txt.
//
// Every `evidence` item must be true of work Zain has done: the resume, a
// writing sample, or Doc Health. State facts; don't argue the case.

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
  evidence: Evidence[];
}

/** Shown on every area page, so that readers know where the experience was gained. */
export const INDUSTRIES = 'Enterprise software, machine learning, online retail, and supply chain';

const CASE_STUDY = { href: '/work/doc-health/', label: 'Doc Health case study' };
const AUTH = '/work/authenticate-to-the-cove-api/';
const OMS = '/work/cove-commerce-accelerator-for-meridian-oms/';
const SRI = '/work/update-sri-hash-values-cove-cartridge/';
const POST = '/work/ai-documentation-quality-scoring-tool-social-post/';

export const FIELDS: Field[] = [
  {
    slug: 'knowledge-and-content-strategy',
    title: 'Knowledge management and content strategy',
    summary: 'Content audits, information architecture, publishing platforms, and maintenance.',
    roles: [
      'Knowledge management',
      'Content strategy',
      'Information architecture',
      'Content governance',
    ],
    evidence: [
      {
        heading: 'Library-wide content review',
        text: 'Designed and built Doc Health, which reviews each guide in a documentation library, ranks the results by urgency, and checks guides against their source documents.',
        link: CASE_STUDY,
      },
      {
        heading: 'Platform migration',
        text: 'Led the migration of H2O.ai’s documentation platform to Docusaurus and integrated publishing with the build pipeline.',
      },
      {
        heading: 'Prioritization',
        text: 'Analyzed user feedback at H2O.ai to identify documentation gaps and prioritize updates. At Amazon, collects and distributes developer feedback that informs documentation strategy.',
      },
      {
        heading: 'Machine-readable content',
        text: 'Publishes the documents on this site in HTML and Markdown, with an index for AI agents and retrieval systems.',
        link: { href: '/llms.txt', label: 'Content index (llms.txt)' },
      },
    ],
  },
  {
    slug: 'ux-writing-and-product-education',
    title: 'UX writing and product education',
    summary: 'Interface text, onboarding, task-based guides, and instructional content.',
    roles: ['UX writing', 'Product education', 'Instructional design', 'Content development'],
    evidence: [
      {
        heading: 'Interface text',
        text: 'Wrote the interface text for Doc Health, including status labels and a specific message for each reason that a review can fail.',
        link: CASE_STUDY,
      },
      {
        heading: 'UX text evaluation',
        text: 'Tested in-product text at H2O.ai for clarity and usability, and identified improvements through hands-on use of the application.',
      },
      {
        heading: 'Task-based instruction',
        text: 'Wrote an authentication guide that introduces each concept before the step that requires it, with sample requests, responses, and errors.',
        link: { href: AUTH, label: 'Authenticate to the Cove API' },
      },
      {
        heading: 'Mentoring',
        text: 'Mentored junior writers at H2O.ai on writing style, tools, and workflows.',
      },
    ],
  },
  {
    slug: 'product-and-project-management',
    title: 'Product and project management',
    summary: 'Requirements, scope, delivery, and coordination across teams.',
    roles: ['Product management', 'Project management'],
    evidence: [
      {
        heading: 'Product definition',
        text: 'Defined the users, scope, and design principles for Doc Health, and developed it from a single-document extension into an application for a full library.',
        link: CASE_STUDY,
      },
      {
        heading: 'Migration leadership',
        text: 'Led the migration of H2O.ai’s documentation platform to Docusaurus.',
      },
      {
        heading: 'Team coordination',
        text: 'Led weekly stand-up meetings with the H2O.ai documentation team to set priorities, resolve roadblocks, and align with product timelines.',
      },
      {
        heading: 'Launch support',
        text: 'Works with product managers, engineers, and solutions architects at Amazon on documentation for the launch of Amazon Supply Chain Services.',
      },
    ],
  },
  {
    slug: 'procedures-and-regulated-documentation',
    title: 'Procedures and controlled documents',
    summary: 'Standard procedures, version control, review and approval, and traceable records.',
    roles: [
      'Standard operating procedures (SOPs)',
      'Document control',
      'Medical device and pharmaceutical writing',
      'Defense documentation',
      'Legal support',
    ],
    evidence: [
      {
        heading: 'Security procedure',
        text: 'Wrote a procedure for updating script integrity values, with numbered steps, exact file locations, and a manual alternative.',
        link: { href: SRI, label: 'Update subresource integrity hash values' },
      },
      {
        heading: 'Review and approval',
        text: 'Reviews and approves technical content at Amazon for accuracy, clarity, and compliance with company standards.',
      },
      {
        heading: 'Traceable records',
        text: 'Designed Doc Health to keep a permanent record of each review, including the findings, the exact text version, and the date.',
        link: CASE_STUDY,
      },
      {
        heading: 'Partner validation',
        text: 'Built a pipeline that converted documentation to PDF for the Dell AI Factory validation of H2O AI Cloud.',
      },
    ],
  },
  {
    slug: 'proposals-policy-and-communications',
    title: 'Proposals, policy, and communications',
    summary: 'Solution overviews, standards, and external communication for decision-makers.',
    roles: [
      'Proposal writing and procurement',
      'Grant writing',
      'Public policy and governance',
      'Copywriting',
      'Marketing',
    ],
    evidence: [
      {
        heading: 'Solution overview',
        text: 'Wrote an integration overview for enterprise architects that covers benefits, use cases, architecture, and deployment.',
        link: { href: OMS, label: 'Cove Commerce accelerator for Meridian OMS' },
      },
      {
        heading: 'Standards for AI use',
        text: 'Set the operating rules for Doc Health: findings require evidence, incomplete reviews are disclosed, and people make the final decision.',
        link: CASE_STUDY,
      },
      {
        heading: 'External communication',
        text: 'Wrote a short public summary of an internal tool for readers outside the company.',
        link: { href: POST, label: 'Doc Health: social media post' },
      },
    ],
  },
];
