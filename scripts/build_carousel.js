// Turn a carousel HTML file (one <section class="slide"> per slide, 1080x1350) into PNGs.
//   node scripts/build_carousel.js content/carousels/how-code-decides.html output/carousels/how-code-decides
// Writes slide01.png, slide02.png, ... (Instagram carousel: 4:5, 1080x1350, up to 20 images).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const [src, outDir] = process.argv.slice(2);
  if (!src || !outDir) { console.error('usage: node build_carousel.js <html> <out_dir>'); process.exit(1); }
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(src));
  await page.evaluate(() => document.fonts.ready);
  const slides = await page.$$('section.slide');
  for (let i = 0; i < slides.length; i++) {
    const file = path.join(outDir, `slide${String(i + 1).padStart(2, '0')}.png`);
    await slides[i].screenshot({ path: file });
    console.log(file);
  }
  await browser.close();
})();
