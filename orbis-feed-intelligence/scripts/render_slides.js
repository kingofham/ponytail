// Render a carousel to one PNG per slide plus slides.json (text per slide).
//
//   node render_slides.js <input> <outdir> [--page <pageId>]
//
// <input> is one of:
//   - a Claude Design canvas: path to project/canvas.json (artboards = slides,
//     ordered top-to-bottom then left-to-right; --page keeps one page)
//   - one .dc.html artboard
//   - a plain HTML artifact: elements with [data-slide] or .slide are slides;
//     with neither, the whole page is one slide.
//
// shortcut: .dc.html is rendered without the Design runtime (support.js): {{holes}}
// take their data-props defaults and <sc-for>/<sc-if>/<dc-import> are not expanded.
// Static slides render faithfully; for logic-driven artboards export a PDF from the canvas instead.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

function dcToHtml(src) {
  const m = src.match(/data-props='([^']*)'/);
  let props = {};
  try { props = m ? JSON.parse(m[1].replace(/&#39;/g, "'").replace(/&amp;/g, '&')) : {}; } catch (e) { props = {}; }
  const size = props.$preview || {};
  const html = src
    .replace(/<script src="\.\/support\.js"><\/script>/, '')
    .replace(/<script type="text\/x-dc"[\s\S]*?<\/script>/, '')
    .replace(/\{\{\s*([\w$.]+)\s*\}\}/g, (_, k) => (props[k] && props[k].default !== undefined ? props[k].default : ''));
  return { html, width: size.width, height: size.height };
}

function slidesFromCanvas(file, page) {
  const dir = path.dirname(file);
  const canvas = JSON.parse(fs.readFileSync(file, 'utf8'));
  const pageIds = (canvas.pages || []).map((p) => p.id);
  return Object.entries(canvas.boards)
    .filter(([, b]) => !page || (b.page || pageIds[0]) === page)
    .sort(([, a], [, b]) => a.y - b.y || a.x - b.x)
    .map(([name, b]) => ({ name, title: b.title || name, file: path.join(dir, name), w: b.w, h: b.h }));
}

async function main() {
  const [input, outdir] = process.argv.slice(2);
  const pi = process.argv.indexOf('--page');
  const page = pi > 0 ? process.argv[pi + 1] : null;
  if (!input || !outdir) throw new Error('usage: node render_slides.js <input> <outdir> [--page id]');
  fs.mkdirSync(outdir, { recursive: true });
  const browser = await chromium.launch();
  const out = [];
  try {
    if (input.endsWith('canvas.json') || input.endsWith('.dc.html')) {
      const boards = input.endsWith('canvas.json')
        ? slidesFromCanvas(input, page)
        : [{ name: path.basename(input), title: path.basename(input), file: input }];
      for (const [i, b] of boards.entries()) {
        const { html, width, height } = dcToHtml(fs.readFileSync(b.file, 'utf8'));
        const w = b.w || width || 1080;
        const h = b.h || height || 1350;
        const p = await browser.newPage({ viewport: { width: w, height: h } });
        await p.setContent(html, { waitUntil: 'load', timeout: 15000 }).catch(() => {});
        const png = path.join(outdir, `slide-${String(i + 1).padStart(2, '0')}.png`);
        await p.screenshot({ path: png, clip: { x: 0, y: 0, width: w, height: h } });
        out.push({ n: i + 1, source: b.name, title: b.title, png, size: `${w}x${h}`, text: (await p.innerText('body')).trim() });
        await p.close();
      }
    } else {
      const p = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
      await p.goto('file://' + path.resolve(input), { waitUntil: 'load', timeout: 15000 }).catch(() => {});
      let els = await p.$$('[data-slide]');
      if (!els.length) els = await p.$$('.slide');
      if (!els.length) els = [await p.$('body')];
      for (const [i, el] of els.entries()) {
        const png = path.join(outdir, `slide-${String(i + 1).padStart(2, '0')}.png`);
        await el.screenshot({ path: png });
        const box = await el.boundingBox();
        out.push({ n: i + 1, source: path.basename(input), png, size: `${Math.round(box.width)}x${Math.round(box.height)}`, text: (await el.innerText()).trim() });
      }
    }
  } finally {
    await browser.close();
  }
  fs.writeFileSync(path.join(outdir, 'slides.json'), JSON.stringify(out, null, 2));
  console.log(`${out.length} slides -> ${outdir}`);
}

main().catch((e) => { console.error(e.message); process.exit(1); });
