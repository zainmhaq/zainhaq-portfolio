import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { FIELDS } from '../data/fields';

export const GET: APIRoute = async ({ site }) => {
  const base = (site ?? new URL('https://zainmhaq.com')).href.replace(/\/$/, '');
  const samples = (await getCollection('samples')).sort((a, b) => a.data.order - b.data.order);

  const urls = [
    '/',
    '/work/doc-health/',
    ...FIELDS.map((f) => `/fields/${f.slug}/`),
    ...samples.map((s) => `/work/${s.id}/`),
  ];

  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls.map((u) => `  <url><loc>${base}${u}</loc></url>`),
    '</urlset>',
    '',
  ].join('\n');

  return new Response(body, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
