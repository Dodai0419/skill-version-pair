import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
try {
  const {version} = JSON.parse(readFileSync('package.json','utf8'));
  for (const file of ['plugin.json','marketplace.json']) {
    const target = resolve('.claude-plugin',file);
    const src = readFileSync(target,'utf8');
    const current = text => {
      const data = JSON.parse(text);
      return (file === 'plugin.json' ? data : data.plugins[0]).version;
    };
    const old = current(src);
    if (old === version) {
      console.log(`${file} version is ${version} (already in sync)`);
    } else if (process.argv.includes('--check')) {
      console.error(`${file} version is ${old}, package.json is ${version}. Run \`node scripts/sync-plugin-version.mjs\`.`);
      process.exitCode = 1;
    } else {
      const updated = src.replace(/("version"\s*:\s*")[^"]*(")/,`$1${version}$2`);
      if (current(updated) !== version) {
        console.error(`Could not find a version field to replace in ${target}.`);
        process.exit(1);
      }
      writeFileSync(target,updated);
      console.log(`${file} version ${old} -> ${version}`);
    }
  }
} catch {
  console.error('Expected valid package.json and Claude plugin manifests in the working directory.');
  process.exit(2);
}

