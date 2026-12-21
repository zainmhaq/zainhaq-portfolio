import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { FIELDS } from '../data/fields';
import { CONTACT, DESCRIPTION, TAGLINE } from '../site';

// llms.txt — a curated map of this site for AI agents.
// Spec: https://llmstxt.org/
export const GET: APIRoute = async ({ site }) => {
  const base = (site ?? new URL('https://zainmhaq.com')).href.replace(/\/$/, '');
  const samples = (await getCollection('samples')).sort((a, b) => a.data.order - b.data.order);
  const projects = await getCollection('projects');

  const lines = [
    `# Zain Haq · ${TAGLINE}`,
    '',
    `> ${DESCRIPTION} His current title is Technical Writer. He previously led the`,
    '> documentation platform migration to Docusaurus at H2O.ai. Contact:',
    `> ${CONTACT.email}.`,
    '',
    'Writing samples of published documentation use fictional company and product names; the',
    'technical content is representative of the published versions.',
    '',
    '## Case studies',
    '',
    ...projects.map((p) => `- [${p.data.title}](${base}/work/${p.id}.md): ${p.data.summary}`),
    '',
    '## Fields',
    '',
    ...FIELDS.map(
      (f) => `- [${f.title}](${base}/fields/${f.slug}/): ${f.summary} Related roles: ${f.roles.join(', ')}.`
    ),
    '',
    '## Writing samples',
    '',
    ...samples.map(
      (s) => `- [${s.data.title}](${base}/work/${s.id}.md): ${s.data.docType} for ${s.data.audience.charAt(0).toLowerCase() + s.data.audience.slice(1)}. ${s.data.summary}`
    ),
    '',
    '## Optional',
    '',
    `- [Full portfolio content](${base}/llms-full.txt): everything above in one file`,
    `- [Home page](${base}/): selected work, fields, background, and contact details`,
    `- [Resume](${base}${CONTACT.resume}): one-page PDF`,
    `- [LinkedIn](${CONTACT.linkedin}): professional profile`,
    `- [GitHub](${CONTACT.github}): code, including this site's source`,
    '',
  ];

  return new Response(lines.join('\n'), {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
