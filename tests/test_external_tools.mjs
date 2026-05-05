import test from 'node:test';
import assert from 'node:assert/strict';
import { commandPlan, listTools, parseArgs, runPlan } from '../.claude/skills/seo-aeo/scripts/external_tools.mjs';

test('lists supported tools', () => {
  const names = listTools().map((tool) => tool.name);
  assert.ok(names.includes('lighthouse'));
  assert.ok(names.includes('unlighthouse'));
  assert.ok(names.includes('linkinator'));
});

test('plans lighthouse as ephemeral npx command', () => {
  const plan = commandPlan('lighthouse', { url: 'https://example.com', out: '.seo-aeo/out' });
  assert.equal(plan.command, 'npx');
  assert.ok(plan.args.includes('--yes'));
  assert.ok(plan.args.includes('lighthouse'));
  assert.equal(plan.mutates_target_dependencies, false);
});

test('run without execute is skipped', () => {
  const plan = commandPlan('linkinator', { url: 'https://example.com', out: '.seo-aeo/out' });
  const result = runPlan(plan, false);
  assert.equal(result.skipped, true);
  assert.equal(result.reason, 'run requires --execute');
});

test('plan requires explicit url', () => {
  assert.throws(() => commandPlan('lighthouse', { out: '.seo-aeo/out' }), /--url is required/);
});

test('plan requires explicit out', () => {
  assert.throws(() => commandPlan('lighthouse', { url: 'https://example.com' }), /--out is required/);
});

test('parse execute flag', () => {
  const parsed = parseArgs(['run', '--tool', 'lighthouse', '--url', 'https://example.com', '--out', '.seo-aeo/out', '--execute']);
  assert.equal(parsed.subcommand, 'run');
  assert.equal(parsed.options.execute, true);
  assert.equal(parsed.options.tool, 'lighthouse');
});
