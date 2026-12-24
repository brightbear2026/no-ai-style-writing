# no-ai-style-writing

写中文时去掉 AI 味：18 条可执行红线，1 个门禁脚本，1 张人工核对清单。文档、说明稿、报告、讲义、论文、幻灯片、图内文字、邮件和文案都能用。

[English](README.en.md) | [规则全文](references/writing_redlines.md) | MIT

## AI 写的中文，毛病常常在选词和句尾

「赋能」「抓手」「护城河」把具体动作藏在比喻后面。「旨在」「予以」「加以」让句子变得生硬。「然而」「此外」「综上」只是把句子接在一起，没有增加信息。读起来最累的还有重复：开头复述问题，结尾再总结一遍，同一个意思正说反说各一次。

这个技能把这些毛病写成 18 条规则。已经能机器判断的，交给脚本。需要看语境的，交给人工核对清单。你只要说一句「用 no-ai-style-writing 写这段中文」或「用 no-ai-style-writing 审这份稿」。

## 看一个改稿示例

原稿：

> 该方案旨在通过全方位打造数据底座，赋能业务实现高效闭环；此外，我们将持续进行优化，助力团队实现降本增效。

门禁脚本会报告 6 处硬禁和 2 处待审。按第十八条改成：

> 这个方案把订单数据统一存放在一张表里。财务和仓库读取同一份库存，对账不用再手工导表。

改后的每句话都有明确的执行者，「统一存放」和「读取」也写成了具体动作。

## 三条使用路径

- **写作**：说「用 no-ai-style-writing 写这段中文」。技能先读十八条，再按规则起草。
- **改稿**：说「用 no-ai-style-writing 审这份稿」。技能按规则改完，跑脚本，再对照人工清单。
- **门禁**：在本地或 CI 直接运行脚本，硬禁命中即失败，可以拦住提交里新出现的 AI 腔。

## 安装

### DeepSeek Harness

在插件市场搜索 `no-ai-style-writing`，或运行：

```sh
dsh plugin add github:brightbear2026/no-ai-style-writing
```

安装后会多出 `no-ai-style-writing` 技能。在对话里直接说「用 no-ai-style-writing 审这份稿」即可。插件只注册一个技能，不添加工具、命令或面板。门禁脚本需要 Python 3.8 或更新版本。

### Claude Code

```sh
git clone https://github.com/brightbear2026/no-ai-style-writing.git ~/.claude/skills/no-ai-style-writing
```

### Claude 桌面版

在 [Releases](https://github.com/brightbear2026/no-ai-style-writing/releases) 页下载 `no-ai-style-writing.skill`，在对话里附上它，界面会出现「Save skill」按钮。

### Codex 和其他兼容 SKILL.md 的工具

把仓库复制到工具读取 skills 的目录。`agents/openai.yaml` 提供了 Codex 的界面字段。

## 门禁脚本可以直接接进 CI

```bash
python3 scripts/lint_redlines.py 草稿.md
python3 scripts/lint_redlines.py --html 页面.html
python3 scripts/lint_redlines.py -r docs/
python3 scripts/lint_redlines.py --strict 草稿.md
```

有硬禁命中时退出码为 1，可以用作 pre-commit 或 CI 门禁。`--strict` 把待审项也算失败。引号内的提及、引用块和代码块自动豁免。只依赖 Python 标准库，Python 3.8 以上可用。

把这一行放进 CI 的一个 step 就行：

```yaml
- run: python3 scripts/lint_redlines.py -r docs/
```

脚本列出的待审项要人看语境。「进行」是不是动词外壳，「闭环」是不是技术对象，「目前」「当前」有没有带日期。清单 [`assets/review-checklist.md`](assets/review-checklist.md) 覆盖脚本查不到的条款：主语和执行者、同一内容的重复次数、标题是否写成判断句、加粗是否克制、缩略语是否首现展开。

## 十八条红线覆盖哪些毛病

- **第一至四条：选词。** 不用比喻性商务词、书面腔硬词、让人猜意思的抽象词和无证据套话，全文只留一个主比喻。
- **第五至九条：句子与格式。** 写完整句子，补出执行者，删掉冗词，禁分号、破折号和空洞连接词，日期写自然中文。
- **第十至十四条：篇章。** 同一内容最多写两次，先讲问题再讲办法，标题写判断句，正文不写元叙述，缩略语首现展开。
- **第十五至十七条：论证。** 引用原样并交代口径，不写防御性句式，观点带观察分析链。
- **第十八条：成文自查。** 通读全文，跑门禁脚本，再对照人工清单。

每条规则的正反例和来源见 [`references/writing_redlines.md`](references/writing_redlines.md)。

## 目录

- `SKILL.md` 技能入口，触发条件与流程。
- `references/writing_redlines.md` 十八条全文与来源。
- `scripts/lint_redlines.py` 门禁脚本。
- `assets/review-checklist.md` 人工核对清单。
- `agents/openai.yaml` Codex 的界面字段。
- `dsh/SKILL.md` DeepSeek Harness 里的技能入口。
- `index.mjs`、`package.json`、`cordis.patch.yml` 和 `locale/` 一起把技能装进 DeepSeek Harness 插件市场。
- `icon.svg` 插件图标。

## 来源与致谢

规则骨架来自 HAL 在 freee QA Advent Calendar 2026 第 9 日发表的《製品マニュアルの書き方をAIに教えたら、読みやすい文章を書くようになった話》（https://developers.freee.co.jp/entry/freee-qa-advent-calendar2026-day9）。这篇文章把产品手册写作的八条规则逐条教给 AI，并整理成 CLAUDE.md。技术写作的选词与句子传统可以对照 JTF 日本語標準スタイルガイド和 TC 協会日本語スタイルガイド。其余条款来自 2026 年 11 月至 12 月的多轮中文审稿。逐条来源见规则全文的文末。

## License

MIT
