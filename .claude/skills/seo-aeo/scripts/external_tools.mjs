#!/usr/bin/env node
import { spawnSync } from 'node:child_process';

const TOOLS = {
  lighthouse: {
    description: 'Run Lighthouse against an explicit URL using npx without changing package files.',
    command: ({ url, out }) => ['npx', ['--yes', 'lighthouse', url, '--output=json', `--output-path=${out}/lighthouse.json`, '--chrome-flags=--headless']],
  },
  unlighthouse: {
    description: 'Run Unlighthouse with ephemeral npx tooling against an explicit site URL.',
    command: ({ url, out }) => ['npx', ['--yes', 'unlighthouse', '--site', url, '--outputPath', out]],
  },
  linkinator: {
    description: 'Run Linkinator link checks with ephemeral npx tooling against an explicit URL.',
    command: ({ url, out }) => ['npx', ['--yes', 'linkinator', url, '--format', 'json', '--output', `${out}/links.json`]],
  },
};

function parseArgs(argv) {
  const [subcommand, ...rest] = argv;
  const options = { _: [], execute: false };
  for (let i = 0; i < rest.length; i += 1) {
    const arg = rest[i];
    if (arg === '--execute') {
      options.execute = true;
    } else if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const value = rest[i + 1];
      if (!value || value.startsWith('--')) {
        throw new Error(`${arg} requires a value`);
      }
      options[key] = value;
      i += 1;
    } else {
      options._.push(arg);
    }
  }
  return { subcommand, options };
}

function listTools() {
  return Object.entries(TOOLS).map(([name, config]) => ({ name, description: config.description }));
}

function commandPlan(toolName, options) {
  const tool = TOOLS[toolName];
  if (!tool) {
    throw new Error(`Unsupported tool: ${toolName}`);
  }
  if (!options.url) {
    throw new Error('--url is required for plan/run');
  }
  if (!options.out) {
    throw new Error('--out is required for plan/run');
  }
  const [command, args] = tool.command({ url: options.url, out: options.out });
  return {
    tool: toolName,
    description: tool.description,
    command,
    args,
    execute_required: true,
    mutates_target_dependencies: false,
    output_dir: options.out,
  };
}

function runPlan(plan, execute) {
  if (!execute) {
    return { skipped: true, reason: 'run requires --execute', plan };
  }
  const result = spawnSync(plan.command, plan.args, { stdio: 'inherit' });
  return { skipped: false, status: result.status ?? 1, signal: result.signal };
}

function printJson(value) {
  process.stdout.write(`${JSON.stringify(value, null, 2)}\n`);
}

function main(argv = process.argv.slice(2)) {
  const { subcommand, options } = parseArgs(argv);
  if (!subcommand || subcommand === 'help') {
    printJson({ usage: 'external_tools.mjs list|plan|run --tool <name> --url <url> --out <dir> [--execute]', tools: listTools() });
    return 0;
  }
  if (subcommand === 'list') {
    printJson({ tools: listTools() });
    return 0;
  }
  if (subcommand === 'plan') {
    printJson(commandPlan(options.tool, options));
    return 0;
  }
  if (subcommand === 'run') {
    const plan = commandPlan(options.tool, options);
    const result = runPlan(plan, options.execute);
    printJson(result);
    return result.status ?? 0;
  }
  throw new Error(`Unsupported subcommand: ${subcommand}`);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  try {
    process.exitCode = main();
  } catch (error) {
    process.stderr.write(`${error.message}\n`);
    process.exitCode = 1;
  }
}

export { TOOLS, parseArgs, commandPlan, listTools, runPlan, main };
