// Publish approved posts whose time has come.
//
// Each post waits in scheduled/<YYYY-MM-DDTHHMM>/ (UK time), outside the site
// build: one <slug>.md plus images/. When due, the post moves to
// src/content/news/ and its images to the uploads folder its markdown names.
//
//   --wait N   if a post is due within N minutes, wait for it first
//   --now T    pretend the UK time is T (for dry runs)
import fs from 'node:fs';
import path from 'node:path';

const arg = (name) => { const i = process.argv.indexOf(name); return i > 0 ? process.argv[i + 1] : ''; };
const ukNow = () =>
  new Date().toLocaleString('sv-SE', { timeZone: 'Europe/London' }).slice(0, 16).replace(' ', 'T').replace(':', '');
const minutes = (t) => Date.parse(`${t.slice(0, 13)}:${t.slice(13)}Z`) / 60_000;
const pending = () =>
  fs.existsSync('scheduled') ? fs.readdirSync('scheduled').filter((d) => /^\d{4}-\d{2}-\d{2}T\d{4}$/.test(d)).sort() : [];

const pretend = arg('--now');
if (!pretend) {
  const limit = Number(arg('--wait') || 0);
  const next = pending().find((d) => d > ukNow());
  if (next && minutes(next) - minutes(ukNow()) <= limit) {
    console.log(`Waiting for ${next}`);
    while (ukNow() < next) await new Promise((r) => setTimeout(r, 5000));
  }
}

const now = pretend || ukNow();
for (const due of pending().filter((d) => d <= now)) {
  const dir = path.join('scheduled', due);
  for (const file of fs.readdirSync(dir).filter((f) => f.endsWith('.md'))) {
    const md = fs.readFileSync(path.join(dir, file), 'utf8');
    for (const [, url] of md.matchAll(/(\/media\/uploads\/[\w./-]+)/g)) {
      const from = path.join(dir, 'images', path.basename(url));
      const to = path.join('public', url);
      if (!fs.existsSync(from) && !fs.existsSync(to)) throw new Error(`${file}: missing image ${url}`);
      if (!fs.existsSync(from)) continue;
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.renameSync(from, to);
    }
    fs.renameSync(path.join(dir, file), path.join('src/content/news', file));
    console.log(`Published ${file}`);
  }
  fs.rmSync(dir, { recursive: true });
}
