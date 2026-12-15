# no-ai-style-writing

中文去 AI 化写作与表达红线：十八条规则、一个门禁脚本、一张人工核对清单。

AI 写出的中文语法正确却难读，痕迹集中在两处，选词和句尾。本技能把这两处的毛病写成十八条可执行规则，配脚本把能自动检查的部分变成门禁，再配清单补脚本查不到的条款。适用于文档、说明稿、报告、讲义、论文、幻灯片文字、图内文字、邮件与文案的生成与审校，可以装进 Claude Code、Claude 桌面版或任何兼容 SKILL.md 的工具。

## 安装

Claude Code：

```bash
git clone <本仓库地址> ~/.claude/skills/no-ai-style-writing
```

Claude 桌面版：在 Releases 页下载 `no-ai-style-writing.skill`，或在对话里附上该文件，界面会出现「Save skill」按钮。

Codex 或其他兼容 SKILL.md 的工具：把本目录复制到工具的 skills 目录，`agents/openai.yaml` 提供了界面字段。

## 用法

对 Claude 说「用 no-ai-style-writing 写这段中文」或「用 no-ai-style-writing 审这份稿」即可。技能内部流程是三步：动笔前读十八条，写完跑门禁脚本，再按人工清单核对脚本覆盖不到的条款。

脚本可以单独使用：

```bash
python3 scripts/lint_redlines.py 草稿.md
python3 scripts/lint_redlines.py --html 页面.html
python3 scripts/lint_redlines.py -r docs/
python3 scripts/lint_redlines.py --strict 草稿.md
```

有硬禁命中时退出码为 1，可以直接做 pre-commit 或 CI 门禁。引号内的提及、引用块与代码块自动豁免。「进行」「实施」「闭环」「目前」「当前」「页码指代」「方位词」这类要看语境的词只列为待审项，不加 `--strict` 不影响退出码。只依赖标准库。

## 十八条速览

一、不用比喻性商务词，写出它指的具体事物。
二、不用书面腔硬词，换成普通词。
三、不写让人猜意思的抽象词，换成动作、参数或后果。
四、比喻全文只留一个，不堆金句，不用无证据套话。
五、正文与标题写完整句子，禁名词碎片与电报体符号。
六、每个动作写明执行者，主语不省。
七、意思不变字数尽量少，承载意思的词不省。
八、禁分号、破折号、空洞连接词、装饰性引号。
九、日期写自然中文，机构写全称，时间词带明确日期。
十、同一内容最多写两次，开头与结尾不复述，禁页码与章节指代。
十一、先讲问题再讲办法，并排要素显式交代关系。
十二、标题写完整判断句，禁口号式标题，加粗有纪律。
十三、正文零元叙述，禁审稿口吻与描述图面的方位词。
十四、缩略语首现展开，代码符号集中对照表。
十五、引用原样不改写，引用带研究对象与口径。
十六、不写防御性句式，项目要求的风险边界提示照常写。
十七、观点带观察分析链。
十八、写完通读全文，交付前跑门禁脚本，再对照人工清单。

## 目录

- `SKILL.md` 技能入口，触发条件与流程。
- `references/writing_redlines.md` 十八条全文与来源。
- `scripts/lint_redlines.py` 门禁脚本。
- `assets/review-checklist.md` 人工核对清单。
- `agents/openai.yaml` Codex 界面字段。

## 来源与致谢

规则骨架来自 HAL 在 freee QA Advent Calendar 2026 第 9 日的文章《製品マニュアルの書き方をAIに教えたら、読みやすい文章を書くようになった話》（https://developers.freee.co.jp/entry/freee-qa-advent-calendar2026-day9），该文把产品手册写作的八条规则逐条教给 AI 并整理成 CLAUDE.md。选词与句子的基础规则属于技术写作传统，可对照 JTF 日本語標準スタイルガイド与 TC 協会日本語スタイルガイド。其余条款来自多轮审稿沉淀的中文写法规则。详见 `references/writing_redlines.md` 文末。

## License

MIT
