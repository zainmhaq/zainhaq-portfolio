import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { FIELDS } from '../data/fields';
import { fieldMarkdown, projectMarkdown, sampleMarkdown } from '../markdown';
import { DESCRIPTION } from '../site';

// llms-full.txt — the case study, field pages, and writing samples in one
// plain-text file, for agents that prefer a single fetch over crawling.
export const GET: APIRoute = async ({ site }) => {
  const base = (site ?? new URL('https://zainmhaq.com')).href.replace(/\/$/, '');
  const samples = (await getCollection('samples')).sort((a, b) => a.data.order - b.data.order);
  const projects = await getCollection('projects');

  const intro = [
    '# Zain Haq: full portfolio content',
    '',
    DESCRIPTION,
    'Writing samples of published documentation use fictional company and product names; the',
    'technical content is representative of the published versions.',
    '',
  ].join('\n');

  const sections = [
    intro,
    ...projects.map(projectMarkdown),
    ...FIELDS.map((f) => fieldMarkdown(f, base)),
    ...samples.map(sampleMarkdown),
  ];

  return new Response(sections.join('\n---\n\n'), {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
