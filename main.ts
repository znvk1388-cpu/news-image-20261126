// Entry program for make.fun competition news-image-20261126
// (Node 22, standard library only, no network).
// The image beside this file, entry.png, is the whole entry: a broadsheet
// front page summing up Thursday 26 November 2026. This program copies it
// to the output directory unchanged, so both grader runs write the same
// bytes. Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
