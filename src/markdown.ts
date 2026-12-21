import type { CollectionEntry } from 'astro:content';
import { INDUSTRIES, type Field } from './data/fields';

// Plain-Markdown versions of the site's content, shared by the .md routes and
// llms-full.txt.

export const sampleMarkdown = ({ data, body }: CollectionEntry<'samples'>) =>
  [
    `# ${data.title}`,
    '',
    `> **Document type:** ${data.docType}`,
    `> **Audience:** ${data.audience}`,
    `> **Purpose:** ${data.purpose}`,
    `> **Note:** ${data.note}`,
    '',
    '---',
    '',
    (body ?? '').trim(),
    '',
  ].join('\n');

export const projectMarkdown = ({ data, body }: CollectionEntry<'projects'>) =>
  [
    `# ${data.title}`,
    '',
    data.purpose,
    '',
    ...data.facts.map((f) => `> **${f.label}:** ${f.value}`),
    `> **Note:** ${data.note}`,
    '',
    '---',
    '',
    (body ?? '').trim(),
    '',
  ].join('\n');

export const fieldMarkdown = (field: Field, base: string) =>
  [
    `# ${field.title}`,
    '',
    field.summary,
    '',
    `Related roles: ${field.roles.join(', ')}`,
    '',
    ...field.evidence.map(
      (e) => `- **${e.heading}.** ${e.text}${e.link ? ` [${e.link.label}](${base}${e.link.href})` : ''}`
    ),
    '',
    `Industry experience: ${INDUSTRIES}`,
    '',
  ].join('\n');
