// Entry point for the world-today-20261128 submission.
//
// This program does exactly one job: it takes the finished front page
// at assets/entry.png and places a byte-for-byte copy at
// /output/entry.png, then proves the copy is faithful. It never renders
// anything, never touches the network, and never writes inside the repo.

import { createHash } from "node:crypto";
import { copyFile, mkdir, readFile, stat } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024; // the bounty caps the image at 1 MiB

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "assets", "entry.png");
const target = "/output/entry.png";

function sha256(data: Buffer): string {
  return createHash("sha256").update(data).digest("hex");
}

async function main(): Promise<void> {
  const original = await readFile(source);
  if (original.length > MAX_BYTES) {
    throw new Error(`assets/entry.png is ${original.length} bytes, over the 1 MiB cap`);
  }
  if (!original.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC)) {
    throw new Error("assets/entry.png does not start with the PNG signature");
  }

  await mkdir(dirname(target), { recursive: true });
  await copyFile(source, target);

  const copied = await readFile(target);
  const before = sha256(original);
  const after = sha256(copied);
  if (before !== after) {
    throw new Error(`copy mismatch: ${before} != ${after}`);
  }
  if (copied.length !== original.length) {
    throw new Error(
      `size mismatch after copy: ${original.length} -> ${copied.length} bytes`,
    );
  }
  const info = await stat(target);
  console.log(`copied assets/entry.png -> ${target}`);
  console.log(`sha256: ${after}`);
  console.log(`size: ${info.size} bytes`);
}

main().catch((error: unknown) => {
  console.error(error instanceof Error ? error.message : error);
  process.exit(1);
});
