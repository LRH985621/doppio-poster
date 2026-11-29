// Doppio poster entry: hand POST.json to the grader.
// Node 22, standard library only. Reads MAKEFUN_BOT_DIR (default /bot)
// and MAKEFUN_OUTPUT_DIR (default /output), then copies POST.json across.
// That is all this program does: the entry itself is the X post, and the
// house reads the post's counts from X, not from anything written here.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
try {
  copyFileSync(join(botDir, "POST.json"), join(outDir, "POST.json"));
} catch (error) {
  console.error(`could not copy POST.json from ${botDir}: ${(error as Error).message}`);
  process.exit(1);
}
