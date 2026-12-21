// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';

/**
 * Wrap each Markdown table in a focusable, labelled region so keyboard users
 * can scroll wide tables sideways. The table's accessible name is the
 * sentence that introduces it ("The following table lists..."), when there is one.
 */
function rehypeScrollableTables() {
  return (tree) => {
    let count = 0;
    const walk = (parent) => {
      const kids = parent.children ?? [];
      kids.forEach((node, i) => {
        if (node.type !== 'element') return;
        if (node.tagName !== 'table') return walk(node);
        const prev = kids.slice(0, i).findLast((n) => n.type === 'element');
        const properties = { className: ['table-scroll'], role: 'region', tabIndex: 0 };
        if (prev?.tagName === 'p') {
          prev.properties.id ??= `table-intro-${++count}`;
          properties.ariaLabelledBy = prev.properties.id;
        } else {
          properties.ariaLabel = 'Table';
        }
        kids[i] = { type: 'element', tagName: 'div', properties, children: [node] };
      });
    };
    walk(tree);
  };
}

// https://astro.build/config
export default defineConfig({
  site: 'https://zainmhaq.com',
  // Keep the spaces between inline elements. The default, 'jsx', removes them.
  compressHTML: true,
  vite: {
    build: {
      // Without a target, the CSS minifier uses syntax that Safari 15 ignores,
      // including the media queries for the phone layout.
      cssTarget: ['chrome103', 'edge103', 'firefox102', 'safari15', 'ios15'],
    },
  },
  markdown: {
    // Astro's default Markdown processor doesn't run rehype plugins.
    processor: unified({ rehypePlugins: [rehypeScrollableTables] }),
    shikiConfig: {
      // Dual themes so code blocks follow the site's light/dark toggle. Both
      // keep every token at 4.5:1 or better on the code-block backgrounds
      // (--wash): the light theme's lowest is 4.58:1, the dark theme's 5.17:1.
      themes: {
        light: 'github-light-high-contrast',
        dark: 'github-dark-default',
      },
      defaultColor: false,
    },
  },
});
