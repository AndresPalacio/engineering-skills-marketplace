// Only replay certificates produced by an installed checker in this invocation.
import { spawnSync } from 'node:child_process';
import { existsSync, realpathSync, mkdtempSync, statSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { delimiter, isAbsolute, join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { checkRun } from '../../_shared/checks.mjs';

// Select one existing native distribution for both passes. Never invoke a toolchain installer.
function localLean() {
  const executable = process.platform === 'win32' ? 'lean.exe' : 'lean';
  const paths = process.env.ENG_LEAN_BIN ? [process.env.ENG_LEAN_BIN] :
    (process.env.PATH || '').split(delimiter).filter(isAbsolute).map(dir => join(dir, executable));
  for (const path of paths) {
    if (!isAbsolute(path) || !existsSync(path)) continue;
    const binary = realpathSync(path);
    if (existsSync(resolve(binary, '../../lib/lean/Init.olean'))) return binary;
  }
  throw new Error('Local Lean distribution is unavailable. Installer shims are disabled');
}

function verify(checker, source, spec, ...extra) {
  if (extra.length || !spec || !['lean_review', 'verify_batch', 'verify_worker',
    'verify_handles', 'verify_capture', 'verify_cache', 'verify_date', 'verify_list'].includes(checker))
    throw new Error('Expected CHECKER SOURCE CONTRACT.json');
  const script = fileURLToPath(new URL('./' + checker + '.py', import.meta.url));
  for (const file of [source, spec]) {
    const info = statSync(file);
    if (!info.isFile() || info.size > 1024 * 1024) throw new Error('Expected regular file up to 1 MiB');
  }
  const bytes = readFileSync(source);
  const contract = JSON.parse(readFileSync(spec, 'utf8'));
  const lean = localLean();
  const run = spawnSync('python3', ['-I', script, resolve(source), resolve(spec)],
    { encoding: 'utf8', timeout: 60000, env: { ...process.env, ENG_LEAN_BIN: lean } });
  if (run.error || run.stderr) throw run.error || new Error(run.stderr.slice(0, 500));
  const result = JSON.parse(run.stdout);
  const consistency = checkRun(result, run.status, bytes, contract);
  const evidence = { checkerExit: run.status, consistency, replayExit: null };
  if (consistency === 'incomplete') return { ...result, ...evidence };
  const dir = mkdtempSync(join(tmpdir(), 'eng-proof-'));
  try {
    const { lean_certificate, ...summary } = result;
    const certificate = join(dir, 'Review.lean');
    writeFileSync(certificate, lean_certificate, { mode: 0o600 });
    const env = { ...process.env };
    delete env.LEAN_PATH;
    delete env.LEAN_SRC_PATH;
    const replay = spawnSync(lean, ['Review.lean'], { cwd: dir, env, encoding: 'utf8', timeout: 20000 });
    if (replay.error || replay.status !== 0 || replay.stdout.trim() || replay.stderr.trim())
      throw new Error('Independent replay failed (checker ' + run.status + ', replay ' +
        replay.status + '): ' + String(replay.error || replay.stdout + replay.stderr).slice(0, 500));
    return { ...summary, ...evidence, replayExit: 0, certificate };
  } catch (error) {
    rmSync(dir, { recursive: true, force: true });
    throw error;
  }
}

try {
  const report = verify(...process.argv.slice(2));
  console.log(JSON.stringify(report));
  process.exitCode = report.checkerExit;
} catch (error) {
  console.log(JSON.stringify({ status: 'unverified', reason: error.message }));
  process.exitCode = 2;
}
