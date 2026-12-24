import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

import { createProvider, inject, name, parseFrontmatter } from '../index.mjs'

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)))

test('package manifest declares the DSH bundle and display metadata', () => {
  const pkg = JSON.parse(readFileSync(join(ROOT, 'package.json'), 'utf8'))
  assert.equal(pkg.name, 'dsh-no-ai-style-writing')
  assert.equal(pkg.dsh.bundle.patch, './cordis.patch.yml')

  for (const locale of ['en', 'zh']) {
    const meta = JSON.parse(readFileSync(join(ROOT, 'locale', `${locale}.json`), 'utf8')).meta
    assert.ok(meta.title.length > 0)
    assert.ok(meta.description.length > 0)
  }
})

test('bundle exports one skill candidate pointing at the package', async () => {
  assert.equal(name, 'dsh-no-ai-style-writing')
  assert.deepEqual(inject, ['skills'])

  const provider = createProvider()
  const candidates = await provider.list({})
  assert.equal(candidates.length, 1)

  const candidate = candidates[0]
  assert.equal(candidate.name, 'no-ai-style-writing')
  assert.ok(candidate.description.includes('中文去 AI 化'))
  assert.equal(candidate.resourceBase.kind, 'directory')
  assert.equal(candidate.resourceBase.path, ROOT)
  assert.equal(candidate.path, join(ROOT, 'dsh', 'SKILL.md'))

  const skill = await provider.get(candidate, {})
  assert.ok(skill.content.includes('<skill-dir>/references/writing_redlines.md'))
  assert.ok(skill.content.includes('lint_redlines.py'))
})

test('frontmatter parser reads the skill name and a single-line description', () => {
  const parsed = parseFrontmatter(readFileSync(join(ROOT, 'dsh', 'SKILL.md'), 'utf8'))
  assert.equal(parsed.attrs.name, 'no-ai-style-writing')
  assert.ok(parsed.attrs.description.startsWith('中文去 AI 化写作与表达红线'))
  assert.ok(parsed.body.trimStart().startsWith('# 中文去 AI 化写作与表达红线'))
})

test('lint script returns 1 on a hard hit and 0 on a clean file', () => {
  const dir = mkdtempSync(join(tmpdir(), 'no-ai-style-writing-'))
  try {
    const blocker = join(dir, 'blocker.md')
    const clean = join(dir, 'clean.md')
    writeFileSync(blocker, '该方案旨在通过全方位赋能实现高效闭环；此外，我们将持续进行优化。\n')
    writeFileSync(clean, '这个方案把订单数据统一存放在一张表里。财务和仓库读取同一份库存。\n')

    const script = join(ROOT, 'scripts', 'lint_redlines.py')
    const bad = spawnSync(process.env.PYTHON ?? 'python3', [script, blocker], { encoding: 'utf8' })
    assert.equal(bad.status, 1)
    assert.match(bad.stdout, /硬禁/)

    const good = spawnSync(process.env.PYTHON ?? 'python3', [script, clean], { encoding: 'utf8' })
    assert.equal(good.status, 0)
    assert.match(good.stdout, /\[通过\]/)
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})
