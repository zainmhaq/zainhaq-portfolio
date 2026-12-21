// Reads a Markdown body as a sequence of blocks, so that a document can be
// drawn as a strip (src/components/Structure.astro). Widths come from word
// counts: the drawing changes when the document does.

export type BlockKind = 'heading' | 'text' | 'list' | 'table' | 'code';
export interface Block {
  kind: BlockKind;
  words: number;
}

const count = (text: string) => text.split(/\s+/).filter((w) => /\w/.test(w)).length;

export function structure(body = ''): Block[] {
  const blocks: Block[] = [];
  // Consecutive lines of one kind form one block; headings always stand alone.
  const add = (kind: BlockKind, words: number) => {
    const last = blocks.at(-1);
    if (last && last.kind === kind && kind !== 'heading') last.words += words;
    else blocks.push({ kind, words });
  };

  let fenced = false;
  for (const line of body.split('\n')) {
    const text = line.trim();
    if (text.startsWith('```')) {
      fenced = !fenced;
    } else if (!text) {
      continue;
    } else if (fenced) {
      add('code', count(text));
    } else if (/^#{1,6}\s/.test(text)) {
      add('heading', count(text));
    } else if (text.startsWith('|')) {
      add('table', count(text));
    } else if (/^([-*]|\d+\.)\s/.test(text)) {
      add('list', count(text));
    } else {
      add('text', count(text));
    }
  }
  return blocks;
}
