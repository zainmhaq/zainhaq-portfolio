import type { APIRoute } from 'astro';
import { getCollection, type CollectionEntry } from 'astro:content';
import { sampleMarkdown } from '../../markdown';

// Serves each sample as raw Markdown at /work/<slug>.md — the machine-readable
// twin of the HTML page, for AI agents and anyone who prefers plain text.
export async function getStaticPaths() {
  const samples = await getCollection('samples');
  return samples.map((sample) => ({ params: { slug: sample.id }, props: { sample } }));
}

export const GET: APIRoute<{ sample: CollectionEntry<'samples'> }> = ({ props }) =>
  new Response(sampleMarkdown(props.sample), {
    headers: { 'Content-Type': 'text/markdown; charset=utf-8' },
  });
