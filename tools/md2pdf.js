// 計畫書類 md → 排版 PDF(A4、思源黑體/宋體、頁碼、【　】待填處標黃、「送件版刪掉」段落灰框)
// 用法:NODE_PATH=<含 marked 的 node_modules> node tools/md2pdf.js 輸入.md 輸出.pdf ["頁尾標題"]
// 字型走 Google Fonts(雲端環境經 proxy);抓不到時退回文泉驛正黑
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }

const [, , input, output, footTitle = ''] = process.argv;
if (!input || !output) { console.error('用法:node tools/md2pdf.js 輸入.md 輸出.pdf ["頁尾標題"]'); process.exit(1); }
const md = fs.readFileSync(input, 'utf8').replace(/^---\s*$/gm, '');
let body = marked.parse(md);
body = body.replace(/【([^】]*)】/g, '<span class="fill">【$1】</span>');

// PLAIN=1:純文字排版、不用顏色(老闆 115/12/7)
const PLAIN_CSS = `<style>
:root{--brand:#000;--accent:#000;--tint:#fff;--line:#000;--ink:#000}
h1{color:#000;border-bottom:1.5px solid #000}
h2{color:#000;background:none;padding:0 0 1mm;border-bottom:.8px solid #000;border-radius:0}
h3{color:#000;border-left:none;padding-left:0}
strong{color:#000}
blockquote{background:none;border:none;border-left:none;padding:0 0 0 5mm;color:#000}
th{background:none;color:#000}th,td{border:.7px solid #000}tbody tr:nth-child(even) td{background:none}
code{background:none;padding:0}
.fill{background:none;padding:0}
.internal{border:.8px dashed #000;background:none;color:#000}.internal h2{background:none;color:#000;margin:2mm 0}
.cards>li{border:none;background:none;padding:1mm 0 1mm 8mm}.cards>li::before{background:none;color:#000;width:auto;height:auto;line-height:inherit;top:1mm;left:0;content:counter(c) "."}
</style>`;
const html = `<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&family=Noto+Serif+TC:wght@600;700;900&display=swap" rel="stylesheet">
<style>
@page{size:A4;margin:18mm 17mm 18mm 17mm}
:root{--brand:#5a3a22;--accent:#a8642b;--tint:#f6efe6;--line:#d9cbbb;--ink:#2a2420}
*{box-sizing:border-box}
body{font-family:"Noto Sans TC","WenQuanYi Zen Hei",sans-serif;font-size:10.3pt;line-height:1.72;color:var(--ink);margin:0;text-align:justify}
h1{font-family:"Noto Serif TC","Noto Sans TC",serif;font-weight:900;font-size:19pt;line-height:1.4;color:var(--brand);margin:0 0 4mm;padding-bottom:3.5mm;border-bottom:2.5px solid var(--brand);text-align:left}
h2{font-family:"Noto Serif TC","Noto Sans TC",serif;font-weight:700;font-size:13.2pt;color:#fff;background:var(--brand);padding:1.6mm 4mm;margin:8mm 0 3mm;border-radius:1.5mm;break-after:avoid;text-align:left}
h3{font-size:11pt;font-weight:700;color:var(--brand);margin:5mm 0 1.5mm;padding-left:3mm;border-left:3.5px solid var(--accent);break-after:avoid;text-align:left}
p{margin:1.5mm 0 2.5mm}
ul,ol{margin:1mm 0 3mm;padding-left:6mm}li{margin:.8mm 0}
strong{color:#3d2412;font-weight:700}
blockquote{margin:2mm 0 4mm;padding:2.5mm 4.5mm;background:var(--tint);border-left:4px solid var(--accent);border-radius:0 1.5mm 1.5mm 0;font-size:9.6pt;color:#4a3a2e}
blockquote p{margin:1mm 0}blockquote ul{margin:1mm 0;padding-left:5mm}
table{width:100%;border-collapse:collapse;margin:2mm 0 4mm;font-size:9.3pt;line-height:1.55;page-break-inside:auto}
th{background:#ead9c6;color:#3d2412;font-weight:700;text-align:left}
th,td{border:1px solid var(--line);padding:1.6mm 2.2mm;vertical-align:top;text-align:left}
tr{break-inside:avoid}td:first-child,th:first-child{min-width:21mm}li,blockquote,.internal{text-align:left}tbody tr:nth-child(even) td{background:#fbf8f4}
code{font-family:inherit;background:#f1ebe3;padding:0 1mm;border-radius:1mm;font-size:.95em}
.fill{background:#fff2a8;padding:0 .5mm;border-radius:.8mm}
.internal{border:1.5px dashed #a99a8c;border-radius:2mm;padding:1mm 4mm 2mm;margin:7mm 0 3mm;background:#fafafa;color:#555;font-size:9.3pt;break-inside:avoid}
.internal h2{background:#8d8178;font-size:11pt;margin:2mm -1mm 2mm}
.cards{list-style:none;padding:0;counter-reset:c}
.cards>li{counter-increment:c;position:relative;margin:2.5mm 0;padding:2.5mm 4mm 2.5mm 13mm;border:1px solid var(--line);border-radius:2mm;background:#fffaf4;break-inside:avoid}
.cards>li::before{content:counter(c);position:absolute;left:3.5mm;top:2.6mm;width:7mm;height:7mm;border-radius:50%;background:var(--accent);color:#fff;font-weight:900;text-align:center;line-height:7mm}
</style>${process.env.PLAIN ? PLAIN_CSS : ''}</head><body>${body}
<script>
// 「送件版刪掉」的段落包灰色虛線框
document.querySelectorAll('h2').forEach(h=>{if(!/送件版刪掉/.test(h.textContent))return;const box=document.createElement('div');box.className='internal';h.before(box);let n=h;const list=[];while(n&&!(n!==h&&n.tagName==='H2')){list.push(n);n=n.nextElementSibling}list.forEach(x=>box.appendChild(x))});
// 「亮點」編號清單做成卡片
document.querySelectorAll('p').forEach(p=>{if(/三個亮點/.test(p.textContent)&&p.nextElementSibling?.tagName==='OL')p.nextElementSibling.classList.add('cards')});
</script></body></html>`;

(async () => {
  const opts = process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY }, args: ['--ignore-certificate-errors'] } : {};
  const b = await chromium.launch(opts);
  const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
  await p.setContent(html, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.evaluate(() => document.fonts.ready);
  const fonts = await p.evaluate(() => [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family));
  const foot = `<div style="width:100%;font-size:7.5pt;color:#000;padding:0 17mm;display:flex;font-family:sans-serif"><span>${footTitle}</span><span style="margin-left:auto">第 <span class="pageNumber"></span> 頁／共 <span class="totalPages"></span> 頁</span></div>`;
  await p.pdf({ path: output, preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: foot });
  await b.close();
  console.log('已產出 ' + output + '(字型:' + ([...new Set(fonts)].join('、') || '系統預設') + ')');
})();
