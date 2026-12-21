import type { APIContext } from 'astro';
import { FIELDS, type Field } from '../../data/fields';
import { fieldMarkdown } from '../../markdown';

export function getStaticPaths() {
  return FIELDS.map((field) => ({ params: { slug: field.slug }, props: { field } }));
}

export function GET({ props, site }: APIContext) {
  const { field } = props as { field: Field };
  return new Response(fieldMarkdown(field, new URL(site!).origin), {
    headers: { 'Content-Type': 'text/markdown; charset=utf-8' },
  });
}
