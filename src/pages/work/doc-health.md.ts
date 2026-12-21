import type { APIRoute } from 'astro';
import { getEntry } from 'astro:content';
import { projectMarkdown } from '../../markdown';

// The Doc Health case study as raw Markdown, for AI agents and plain-text readers.
export const GET: APIRoute = async () => {
  const project = await getEntry('projects', 'doc-health');
  if (!project) throw new Error('src/content/projects/doc-health.md is missing');
  return new Response(projectMarkdown(project), {
    headers: { 'Content-Type': 'text/markdown; charset=utf-8' },
  });
};
