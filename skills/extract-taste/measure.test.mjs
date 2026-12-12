import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { copyFileSync, mkdtempSync, rmSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath, pathToFileURL } from 'node:url'

const tool = fileURLToPath(new URL('./measure.mjs', import.meta.url))
function fresh(t) {
  const dir = mkdtempSync(join(tmpdir(), 'taste-'))
  t.after(() => rmSync(dir, {recursive: true, force: true}))
  return dir
}
function run(status, ...args) {
  const r = spawnSync(process.execPath, [tool, ...args], {encoding:'utf8', timeout:120000})
  assert.ifError(r.error)
  assert.equal(r.status, status, r.stderr + r.stdout)
  return r.stdout
}

for (const [id, text, desktop, phone, fragment = '', native = false] of [
  ['cookie-consent', 'Privacy transition', 'hidden', 'hidden'],
  ['cookie-consent', 'Privacy delayed', 'hidden', 'hidden'],
  ['cookie-consent', 'Cookie fragment', 'hidden', 'hidden', '#section'],
  ['', 'Cookie native dialog', 'hidden', 'hidden', '', true],
  ['cookie-consent', 'Choose a language', 'unchanged', 'unchanged'],
  ['', '', 'unchanged', 'unchanged'],
  ['', 'OK only', 'unchanged', 'unchanged'],
  ['notice', 'Privacy choices', 'unchanged', 'unchanged'],
  ['cookie-consent', 'Cookie preferences', 'hidden', 'hidden'],
  ['cookie-consent', 'Cookie preferences mobile', 'unchanged', 'hidden']
]) test('capture ' + (text || 'ordinary actions'), t => {
  const dir = fresh(t), file = join(dir, 'page.html')
  writeFileSync(file, `<!doctype html><meta name="viewport" content="width=device-width">
    <style>body{margin:0;background:#ffffff}
    dialog,[role=dialog]{position:fixed;inset:0;background:#0000ff}
    ${text.endsWith('mobile') ? '@media(min-width:600px){[role=dialog]{display:none}}' : ''}
    ${text.endsWith('transition') ? '[role=dialog]{transition:visibility 200ms}' : ''}
    ${text.endsWith('delayed') ? '[role=dialog]{transition:visibility 200ms 2s}' : ''}
    body.acted::after{content:"";position:fixed;inset:0;background:#ff0000;z-index:99}
    </style><form>${text==='OK only'?'':'<button>Accept invitation</button>'}<button>OK</button></form>
    ${native ? '<dialog open class="cookie-banner" style="margin:0;width:100%;height:100%">'+text+'</dialog>' : id ? '<div role="dialog" id="'+id+'">'+text+'<button>Accept</button></div>' : ''}
    <script>for(const event of ['click','submit','change']) document.addEventListener(event,e=>{
      e.preventDefault();document.body.dataset[event]=String(1+Number(document.body.dataset[event]||0))
      document.body.classList.add('acted')
    },true)</script>`)
  const log = run(0, 'site', pathToFileURL(file).href + fragment, dir)
  const md = readFileSync(join(dir,'digest.md'),'utf8')
  const digest = JSON.parse(readFileSync(join(dir,'digest.json'),'utf8'))
  assert.equal(digest.viewport, 1440)
  assert.ok(Array.isArray(digest.type))
  for (const [view, result] of [['desktop',desktop],['phone',phone]]) {
    const pixel = run(0,'pick',join(dir,view+'-1.png'),'200,300')
    assert.ok(pixel.includes((id==='notice' || text==='Choose a language') ? '#0000ff' : '#ffffff'), pixel)
    for (const output of [log,md]) assert.ok(output.includes(view+': '+result), output)
  }
})

test('capture reports the failed navigation and missing local URL', t => {
  const dir = fresh(t)
  const url = pathToFileURL(join(dir, 'missing.html')).href
  const result = spawnSync(process.execPath, [tool, 'site', url, dir],
    {encoding: 'utf8', timeout: 120000})
  assert.ifError(result.error)
  assert.equal(result.status, 1)
  assert.match(result.stderr, /navigat/i)
  assert.ok(result.stderr.includes(url), result.stderr)
  assert.match(result.stderr, /ERR_FILE_NOT_FOUND/)
})

for (const [target, expected, diagnostic] of [
  ['http://sample:placeholder@127.0.0.1:1/private?token=example#fragment', 'http://127.0.0.1:1', /net::ERR_UNSAFE_PORT/],
  ['htps://example.invalid/private?token=example#fragment', 'htps:', /net::ERR_/]
]) test('capture reports only safe target details for ' + expected, t => {
  const result = spawnSync(process.execPath, [tool, 'site', target, fresh(t)],
    {encoding: 'utf8', timeout: 120000})
  assert.ifError(result.error)
  assert.equal(result.status, 1)
  assert.ok(result.stderr.includes(expected), result.stderr)
  assert.match(result.stderr, diagnostic)
  assert.doesNotMatch(result.stdout + result.stderr, /sample|placeholder|private|token|example|fragment/)
})

test('capture keeps the desktop digest when phone inspection fails', t => {
  const dir = fresh(t), file = join(dir, 'phone-error.html')
  writeFileSync(file, `<!doctype html><meta name="viewport" content="width=device-width">
    <p>Desktop content</p><script>
    if (innerWidth < 600) document.querySelectorAll = () => { throw Error('phone inspection failure') }
    </script>`)
  const result = spawnSync(process.execPath, [tool, 'site', pathToFileURL(file).href, dir],
    {encoding: 'utf8', timeout: 120000})
  assert.ifError(result.error)
  assert.equal(result.status, 1)
  assert.match(result.stderr, /phone inspection failure/)
  const digest = readFileSync(join(dir, 'digest.md'), 'utf8')
  assert.match(digest, /desktop: unchanged/)
  assert.doesNotMatch(digest, /phone: (hidden|unchanged)/)
})

function checkCanvas(t, mode, cards, problem, omitPalette = false) {
  const dir = fresh(t), file = join(dir,'index.html')
  copyFileSync(new URL('./canvas/canvas.js',import.meta.url), join(dir,'canvas.js'))
  const names = ['Source',...(omitPalette ? [] : ['Palette']),...cards,'Signature','Application','Grid','Line','Mark']
  writeFileSync(file,`<!doctype html><html ${mode===null?'':'data-lettering="'+mode+'"'}>
    <head><title>Ink</title><style>:root{--a:1;--b:2;--c:3;--d:4}</style>
    <script src="canvas.js"></script></head><body>
    <!-- Feels: clear
    Rules:
    - Use 2 colours
    - Keep 8px gaps
    - Use 1px lines
    Swaps: none
    Avoid: shadows -->
    ${names.map((name,i)=>`<template id="p${i}" data-name="${name}" data-w="320">
    <style>:host{display:block;background:white}</style>
    <div style="height:48px;background:var(--ink,black)"></div></template>`).join('')}
    </body></html>`)
  const output = run(problem ? 1 : 0, 'check',file,join(dir,'shots'))
  assert.ok(output.includes(problem || 'No problems.'), output)
  assert.ok(readFileSync(join(dir,'shots','p0.png')).length > 0)
}

test('typography applies the required cards for each source', t => {
  const cases = [
    [null, ['Fonts','Type scale'], ''], [null, ['Fonts'], 'Type scale'],
    [null, ['Type scale'], 'Fonts'], ['multiple', ['Fonts','Type scale'], ''],
    ['multiple', ['Fonts'], 'Type scale'], ['single', [], 'Fonts'],
    ['none', [], 'Palette', true], ['none', [], ''], ['single', ['Fonts'], '']
  ]
  for (const row of cases) checkCanvas(t, ...row)
})

test('typography rejects invalid declarations even with both cards', t => {
  for (const value of ['', 'other']) checkCanvas(t, value, ['Fonts','Type scale'], 'data-lettering')
})
