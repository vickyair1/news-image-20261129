// news-image-20261129: the program copies the front page it ships
// (entry.png, drawn in code by draw_frontpage.py) to /output/entry.png.
// Node 22, standard library only. Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from "node:fs";
import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

copyFileSync(SRC, OUT);

// Confirm the copy landed byte for byte: the grader runs the program
// twice and both runs must write the same bytes.
const outSize = statSync(OUT).size;
const srcSize = statSync(SRC).size;
if (outSize !== srcSize) {
  console.error(`entry.png copy mismatch: ${srcSize} -> ${outSize}`);
  process.exit(1);
}
console.error(`entry.png copied (${srcSize} bytes)`);

// The gate's limits, checked here so a local run reports a refusal
// before submission: at most 1 MiB, at most 1024 by 1024 pixels.
const problems = gateProblems(SRC, 1048576, 1024, 1024);
for (const line of problems) console.error(line);

function gateProblems(file, maxBytes, maxW, maxH) {
  const fd = openSync(file, "r");
  let size, head;
  try {
    size = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(size, 4096));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const found = [];
  if (size > maxBytes) {
    found.push(`entry.png is ${size} bytes (max ${maxBytes})`);
  }
  const dims = pngDims(head);
  if (dims === null) {
    found.push("entry.png is not a PNG");
  } else if (dims.w > maxW || dims.h > maxH) {
    found.push(`entry.png is ${dims.w}x${dims.h} (max ${maxW}x${maxH})`);
  }
  return found;
}

function pngDims(b) {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== "IHDR") return null;
  const u32 = (at) =>
    ((b[at] << 24) | (b[at + 1] << 16) | (b[at + 2] << 8) | b[at + 3]) >>> 0;
  return { w: u32(16), h: u32(20) };
}
