// "The Daily Globe" — a dense newspaper front page summing up the world news
// of Friday 27 November 2026 in a single 1024x1024 image.
// The program copies the pre-rendered entry.png beside this file to
// /output/entry.png (world-readable 0644). Rendered by render.py (Pillow).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, copyFileSync } from 'node:fs';
import { join } from 'node:path';

const out = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), out);
chmodSync(out, 0o644);
