# no-ai-style-writing

A writing skill for Chinese that removes AI-style prose: 18 actionable red lines, a lint gate, and a human review checklist. Use it for documents, briefs, reports, handouts, papers, slide text, text inside images, emails, and marketing copy.

[中文](README.md) | [The 18 rules](references/writing_redlines.md) | MIT

## The problems it targets

AI-written Chinese is often grammatically correct and still tiring to read. Corporate metaphors such as `赋能` and `抓手` hide the actual action. Stock connectives such as `然而` and `此外` add no information. The same point is restated at the start and at the end, and headings turn into slogans.

This skill turns those problems into 18 rules. A script handles what can be checked by machine. A checklist covers the parts that need human judgement. Ask for it directly: “use no-ai-style-writing to write this in Chinese” or “use no-ai-style-writing to review this draft”.

## Try one edit

Original:

> 该方案旨在通过全方位打造数据底座，赋能业务实现高效闭环；此外，我们将持续进行优化，助力团队实现降本增效。

The lint script reports six hard failures and two review items. Rewritten under rule 18:

> 这个方案把订单数据统一存放在一张表里。财务和仓库读取同一份库存，对账不用再手工导表。

Every sentence now names who acts, and the verbs describe concrete actions.

## Install

### DeepSeek Harness

Search for `no-ai-style-writing` in the plugin market, or run:

```sh
dsh plugin add github:brightbear2026/no-ai-style-writing
```

This adds the `no-ai-style-writing` skill. Ask for it in conversation, for example “use no-ai-style-writing to review this draft”. The plugin adds one skill and no tools, commands or panels. The lint script needs Python 3.8 or newer.

### Claude Code

```sh
git clone https://github.com/brightbear2026/no-ai-style-writing.git ~/.claude/skills/no-ai-style-writing
```

### Claude desktop

Download `no-ai-style-writing.skill` from [Releases](https://github.com/brightbear2026/no-ai-style-writing/releases), attach it in a conversation, and use the “Save skill” button that appears.

### Codex and other SKILL.md tools

Copy the repository into the skills directory your tool reads. `agents/openai.yaml` supplies the Codex interface fields.

## Run the lint gate

```bash
python3 scripts/lint_redlines.py draft.md
python3 scripts/lint_redlines.py --html page.html
python3 scripts/lint_redlines.py -r docs/
python3 scripts/lint_redlines.py --strict draft.md
```

A hard hit exits with code 1, so the script drops into a pre-commit hook or CI step. `--strict` also fails on review items. Text inside quotation marks, blockquotes and code blocks is exempt. It uses only the Python standard library and supports Python 3.8 and newer.

```yaml
- run: python3 scripts/lint_redlines.py -r docs/
```

Review hits need a human to read the context. `assets/review-checklist.md` covers the clauses a script cannot judge: who performs an action, repeated content, headings that state a claim, restrained bold text, and the first-use expansion of abbreviations.

## What is in the 18 rules

- **Rules 1–4: word choice.** Drop corporate metaphors, stiff formal words, vague abstractions, and unsupported stock phrases. Keep one main metaphor per piece.
- **Rules 5–9: sentences and format.** Write complete sentences, name the actor, cut filler, ban semicolons, em dashes and empty connectives, and write dates in plain Chinese.
- **Rules 10–14: structure.** Say each point at most twice. Lead with the problem before the fix. Headings state a claim. Cut meta-commentary and expand abbreviations on first use.
- **Rules 15–17: evidence and argument.** Quote sources verbatim with their context, avoid defensive phrasing, and connect an opinion to what was observed and analysed.
- **Rule 18: final pass.** Read the whole piece, run the lint gate, then work through the human review checklist.

See [`references/writing_redlines.md`](references/writing_redlines.md) for the full text, examples and sources.

## Package layout

- `SKILL.md`: the skill entry point, triggers and workflow.
- `references/writing_redlines.md`: the 18 rules in full, with sources.
- `scripts/lint_redlines.py`: the lint gate.
- `assets/review-checklist.md`: the human review checklist.
- `agents/openai.yaml`: Codex interface fields.
- `dsh/SKILL.md`: the DeepSeek Harness entry point.
- `index.mjs`, `package.json`, `cordis.patch.yml`, `locale/`: the DeepSeek Harness plugin bundle.
- `icon.svg`: the plugin icon.

## Sources and acknowledgements

The backbone of the rules comes from HAL's article for Day 9 of the freee QA Advent Calendar 2026, 《製品マニュアルの書き方をAIに教えたら、読みやすい文章を書くようになった話》 (https://developers.freee.co.jp/entry/freee-qa-advent-calendar2026-day9). The article taught eight manual-writing rules to an AI and collected them in a CLAUDE.md. The word-choice and sentence conventions follow the JTF 日本語標準スタイルガイド and the TC 協会日本語スタイルガイド. The remaining rules come from several rounds of Chinese manuscript review between November and December 2026. Sources for each rule are listed at the end of the full text.

## License

MIT
