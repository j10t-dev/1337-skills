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
