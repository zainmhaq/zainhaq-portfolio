import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const samples = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/samples' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    docType: z.string(),
    audience: z.string(),
    purpose: z.string(),
    note: z.string(),
    highlights: z.array(z.string()),
    pdf: z.string(),
    order: z.number(),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    purpose: z.string(),
    facts: z.array(z.object({ label: z.string(), value: z.string() })),
    note: z.string(),
  }),
});

export const collections = { samples, projects };
