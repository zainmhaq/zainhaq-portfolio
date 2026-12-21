// Reads a Markdown body as a sequence of blocks and sets them in columns, so
// that a document can be drawn from its own text (src/components/Structure.astro).
//
// Everything sits on one square module. A column is ten modules wide and a line
// of ten words is one module high, so the drawing changes when the document does.

export const COLUMN = 10;
export const GAP = 2;

export type Block =
  | { kind: 'heading'; level: number }
  | { kind: 'text'; words: number }
  | { kind: 'list'; words: number }
  | { kind: 'table'; columns: number; lines: number }
  | { kind: 'code'; widths: number[] };

export type Kind = Block['kind'];

/** A block, or the part of one that fits in a column, `rows` modules high. */
export interface Placed {
  block: Block;
  y: number;
  rows: number;
  /** Lines of this block already drawn in earlier columns. */
  from: number;
}

const count = (text: string) => text.split(/\s+/).filter((w) => /\w/.test(w)).length;
const linesFor = (words: number, perLine = COLUMN) => Math.max(1, Math.ceil(words / perLine));

export function parse(body = ''): Block[] {
  const blocks: Block[] = [];
  let open = false; // the last text or list block continues on the next line
  let fenced = false;

  for (const raw of body.split('\n')) {
    const text = raw.trim();
    const last = blocks.at(-1);

    if (text.startsWith('```')) {
      fenced = !fenced;
      if (fenced) blocks.push({ kind: 'code', widths: [] });
      open = false;
    } else if (fenced) {
      if (last?.kind === 'code' && text) {
        last.widths.push(Math.min(COLUMN, Math.max(2, Math.ceil(raw.trimEnd().length / 8))));
      }
    } else if (!text) {
      open = false;
    } else if (/^#{1,6}\s/.test(text)) {
      blocks.push({ kind: 'heading', level: text.match(/^#+/)![0].length });
      open = false;
    } else if (text.startsWith('|')) {
      if (/^\|[\s:|-]+$/.test(text)) continue;
      const lines = linesFor(count(text));
      if (last?.kind === 'table' && open) last.lines += lines;
      else blocks.push({ kind: 'table', columns: text.split('|').length - 2, lines });
      open = true;
    } else if (/^([-*]|\d+\.)\s/.test(text)) {
      blocks.push({ kind: 'list', words: count(text.replace(/^\S+\s/, '')) });
      open = true;
    } else if (open && (last?.kind === 'text' || last?.kind === 'list')) {
      last.words += count(text);
    } else {
      blocks.push({ kind: 'text', words: count(text) });
      open = true;
    }
  }
  return blocks;
}

export const LIST_INDENT = 2;

const height = (b: Block) =>
  b.kind === 'heading'
    ? 2
    : b.kind === 'text'
      ? linesFor(b.words)
      : b.kind === 'list'
        ? linesFor(b.words, COLUMN - LIST_INDENT)
        : b.kind === 'table'
          ? b.lines
          : b.widths.length;

/** Sets the blocks in columns `rows` modules high. */
export function flow(blocks: Block[], rows: number): Placed[][] {
  const columns: Placed[][] = [[]];
  let y = 0;
  const next = () => {
    columns.push([]);
    y = 0;
  };

  blocks.forEach((block) => {
    let left = height(block);
    let from = 0;
    if (y > 0) y += block.kind === 'heading' ? 2 : 1;
    // A heading stays with the first line of its section.
    if (block.kind === 'heading' && y + 4 > rows) next();
    while (left > 0) {
      // Short blocks stay whole. Longer ones leave two lines or more on each side.
      const room = rows - y;
      if (y > 0 && left > room && (left < 4 || room < 2)) next();
      let take = Math.min(left, rows - y);
      if (left - take === 1 && take > 2) take -= 1;
      columns.at(-1)!.push({ block, y, rows: take, from });
      y += take;
      from += take;
      left -= take;
      if (left > 0) next();
    }
  });
  return columns;
}

/** The lowest height, in steps of four modules, that needs at most `max` columns. */
export function fit(blocks: Block[], max: number, min = 12): number {
  let rows = min;
  while (flow(blocks, rows).length > max) rows += 4;
  return rows;
}

/** SVG path data for one placed block, with its column's left edge at `x`. */
export function draw({ block: b, y, rows, from }: Placed, x: number, top = 0): string {
  const rect = (rx: number, ry: number, w: number, h: number) =>
    w > 0 && h > 0 ? `M${x + rx} ${top + ry}h${w}v${h}h${-w}z` : '';

  switch (b.kind) {
    // A tag with a 45 degree point. Higher levels are longer.
    case 'heading': {
      const w = Math.max(1, 6 - b.level);
      return `M${x} ${top + y}h${w}l1 1l-1 1h${-w}z`;
    }
    // A solid block; the last line is as long as its words.
    case 'text': {
      const total = linesFor(b.words);
      const ends = from + rows === total;
      const tail = b.words - (total - 1) * COLUMN;
      const full = ends ? rows - 1 : rows;
      return rect(0, y, COLUMN, full) + (ends ? rect(0, y + full, Math.max(1, tail), 1) : '');
    }
    // A square bullet, then the item.
    case 'list': {
      const w = COLUMN - LIST_INDENT;
      const total = linesFor(b.words, w);
      const ends = from + rows === total;
      const tail = b.words - (total - 1) * w;
      const full = ends ? rows - 1 : rows;
      return (
        (from === 0 ? rect(0, y, 1, 1) : '') +
        rect(LIST_INDENT, y, w, full) +
        (ends ? rect(LIST_INDENT, y + full, Math.max(1, tail), 1) : '')
      );
    }
    // Vertical bars, one for each column of the table.
    case 'table': {
      const n = Math.min(5, Math.max(1, b.columns));
      const space = COLUMN - (n - 1);
      let at = 0;
      return Array.from({ length: n }, (_, i) => {
        const w = Math.floor((space * (i + 1)) / n) - Math.floor((space * i) / n);
        const bar = rect(at, y, w, rows);
        at += w + 1;
        return bar;
      }).join('');
    }
    // 45 degree hatching, one module high for each line of code.
    case 'code':
      return b.widths
        .slice(from, from + rows)
        .map((w, i) => {
          const line = y + i;
          let d = '';
          for (let k = (from + i) % 2; k + 2 <= w; k += 2) {
            d += `M${x + k} ${top + line + 1}l1 -1h1l-1 1z`;
          }
          return d;
        })
        .join('');
  }
}
