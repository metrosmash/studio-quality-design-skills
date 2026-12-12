#!/usr/bin/env node
// Copies the bundled skills into an agent skills folder so agents
// pick them up without any per-project setup.
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const SKILLS_SRC = path.join(__dirname, "..", "skills");
const BIN_NAME = "studio-quality-skills";

function parseArgs(argv) {
  const flags = { command: "install", project: false, dir: null };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "install" || arg === "uninstall" || arg === "list") flags.command = arg;
    else if (arg === "--project") flags.project = true;
    else if (arg === "--global") flags.project = false;
    else if (arg === "--dir") flags.dir = argv[++i];
    else if (arg.startsWith("--dir=")) flags.dir = arg.slice("--dir=".length);
    else if (arg === "--postinstall") flags.postinstall = true;
  }
  return flags;
}

function targetDir(flags) {
  if (flags.dir) return path.resolve(flags.dir);
  if (flags.project) return path.join(process.cwd(), ".agents", "skills");
  return path.join(os.homedir(), ".agents", "skills");
}

function skillEntries() {
  return fs.readdirSync(SKILLS_SRC).filter((name) => !name.startsWith("."));
}

function install(flags) {
  const dest = targetDir(flags);
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of skillEntries()) {
    fs.cpSync(path.join(SKILLS_SRC, entry), path.join(dest, entry), { recursive: true });
  }
  console.log(`${BIN_NAME}: installed ${skillEntries().length} entries to ${dest}`);
}

function uninstall(flags) {
  const dest = targetDir(flags);
  let removed = 0;
  for (const entry of skillEntries()) {
    const target = path.join(dest, entry);
    if (fs.existsSync(target)) {
      fs.rmSync(target, { recursive: true, force: true });
      removed++;
    }
  }
  console.log(`${BIN_NAME}: removed ${removed} entries from ${dest}`);
}

function list(flags) {
  const dest = targetDir(flags);
  const found = skillEntries().filter((entry) =>
    fs.existsSync(path.join(dest, entry))
  );
  console.log(`${dest}: ${found.length ? found.join(", ") : "(none installed)"}`);
}

function main() {
  const flags = parseArgs(process.argv.slice(2));
  if (!fs.existsSync(SKILLS_SRC)) {
    console.error(`${BIN_NAME}: skills folder not found at ${SKILLS_SRC}`);
    process.exitCode = 1;
    return;
  }
  if (flags.postinstall && process.env.npm_config_global !== "true") {
    console.log(
      `${BIN_NAME}: installed locally. Run \`npx @metrosmash/studio-quality-design-skills install\` to copy the skills into ~/.agent/skills.`
    );
    return;
  }
  if (flags.command === "uninstall") uninstall(flags);
  else if (flags.command === "list") list(flags);
  else install(flags);
}

main();
