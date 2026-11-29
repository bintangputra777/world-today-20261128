// Entry for the make.fun bounty "Sum up 28 November's world news in one image"
// (news-image-20261128).
//
// The program writes the pre-rendered summary image held in this repository
// (assets/entry.png, 1024x1024 PNG) to /output/entry.png. It is the simplest
// program the brief allows: a deterministic copy of an image the repository
// holds. No network, no randomness, no environment input — every run writes
// the same bytes.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot: string = dirname(fileURLToPath(import.meta.url));
const source: string = join(repoRoot, "assets", "entry.png");
const output: string = "/output/entry.png";

mkdirSync(dirname(output), { recursive: true });
copyFileSync(source, output);

// Verify the copy: byte-identical to the source asset, a real PNG,
// and within the 1 MiB bounty limit.
const srcBytes: Buffer = readFileSync(source);
const outBytes: Buffer = readFileSync(output);
const srcHash: string = createHash("sha256").update(srcBytes).digest("hex");
const outHash: string = createHash("sha256").update(outBytes).digest("hex");
if (srcHash !== outHash) {
  throw new Error(`hash mismatch: source ${srcHash} != output ${outHash}`);
}
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!outBytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("output is not a PNG");
}
const size: number = statSync(output).size;
if (size > 1024 * 1024) {
  throw new Error(`output too large: ${size} bytes (> 1 MiB)`);
}
console.log(`wrote ${output} (${size} bytes, sha256 ${outHash})`);
