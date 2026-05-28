#!/usr/bin/env node
// create-dictum-skill — installs the Dictum skill into a Claude Code project.
// Usage:  npx create-dictum-skill

const fs   = require('fs');
const path = require('path');

const DRY_RUN = process.argv.includes('--dry-run');

// ── helpers ──────────────────────────────────────────────────────────────────

function log(msg)  { console.log('\x1b[36m[dictum]\x1b[0m', msg); }
function ok(msg)   { console.log('\x1b[32m[dictum]\x1b[0m', msg); }
function warn(msg) { console.warn('\x1b[33m[dictum]\x1b[0m', msg); }
function err(msg)  { console.error('\x1b[31m[dictum]\x1b[0m', msg); }

function copyRecursive(src, dest) {
  const stat = fs.statSync(src);
  if (stat.isDirectory()) {
    if (!DRY_RUN) fs.mkdirSync(dest, { recursive: true });
    for (const child of fs.readdirSync(src)) {
      // Skip __pycache__ and .pyc files
      if (child === '__pycache__' || child.endsWith('.pyc')) continue;
      copyRecursive(path.join(src, child), path.join(dest, child));
    }
  } else {
    log(`  copy  ${dest}`);
    if (!DRY_RUN) fs.copyFileSync(src, dest);
  }
}

// ── main ─────────────────────────────────────────────────────────────────────

const cwd       = process.cwd();
const skillSrc  = path.join(__dirname, '..'); // root of this package
const skillDest = path.join(cwd, '.claude', 'skills', 'dictum');

log(`Installing Dictum skill → ${skillDest}`);
if (DRY_RUN) warn('DRY RUN — no files will be written');

// Check we're not running inside the package itself
if (cwd === skillSrc) {
  warn('Run this from your Claude Code project root, not inside the skill package.');
  process.exit(1);
}

// Ensure .claude/skills/ exists
if (!DRY_RUN) fs.mkdirSync(path.join(cwd, '.claude', 'skills'), { recursive: true });

// Abort if already installed — user can re-run with --force
if (!DRY_RUN && fs.existsSync(skillDest) && !process.argv.includes('--force')) {
  warn(`${skillDest} already exists. Use --force to overwrite.`);
  process.exit(0);
}

// Items to copy from the package root
const items = ['SKILL.md', 'engine', 'references', 'scripts'];

for (const item of items) {
  const src = path.join(skillSrc, item);
  if (!fs.existsSync(src)) { warn(`Skipping missing item: ${item}`); continue; }
  copyRecursive(src, path.join(skillDest, item));
}

ok(`\nDictum skill installed at .claude/skills/dictum/`);
ok(`Claude Code will pick it up automatically on next session.`);
console.log('');
console.log('  Quick test — ask Claude Code:');
console.log('    "Write a Dictum program that prints Hello World and transpile it to C."');
console.log('');
