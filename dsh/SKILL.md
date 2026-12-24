---
name: no-ai-style-writing
description: 中文去 AI 化写作与表达红线，十八章规则加门禁脚本与人工清单。生成或审校任何中文内容时使用，包括文档、说明稿、报告、讲义、论文、幻灯片文字、图内文字、邮件、文案。触发词有 写作、文风、AI味、AI腔、去AI化、红线、可读性、人话、直白、润色、审稿、自查、lint。用户要求检查一段中文像不像 AI 写的，或要求按写作规范出稿、改稿时，即使没提到本技能也使用。
---

# 中文去 AI 化写作与表达红线

本技能由 DSH 插件 `dsh-no-ai-style-writing` 提供。`<skill_resources>` 里的 Base directory 是技能目录（下称 `<skill-dir>`），里面有十八条全文、门禁脚本和人工核对清单。不要改动 `<skill-dir>` 里的文件，草稿写在当前工作区。

## 流程

1. 动笔前读 `<skill-dir>/references/writing_redlines.md` 的十八条。按任务类型挑重点，说明稿与长文看第十、十二、十三条，研究报告看第十四至十七条，幻灯片看第五、十二条，所有任务都看第一至九条。
2. 写完后用 bash 跑门禁脚本，硬禁命中清零。引号内的提及、引用块与代码块自动豁免。

   ```bash
   python3 "<skill-dir>/scripts/lint_redlines.py" 草稿.md
   python3 "<skill-dir>/scripts/lint_redlines.py" --html 页面.html
   python3 "<skill-dir>/scripts/lint_redlines.py" -r docs/
   python3 "<skill-dir>/scripts/lint_redlines.py" --strict 草稿.md
   ```

   脚本只依赖 Python 3.8 以上的标准库。有硬禁命中时退出码为 1。`--strict` 把待审命中也算失败。`--no-quote-exempt` 连引号内的提及也计数。
3. 脚本列出的待审项逐条看语境。「进行」「实施」是不是动词外壳，「闭环」是不是技术对象，「目前」「当前」有没有带日期，页码指代是不是附录对照表。
4. 对照 `<skill-dir>/assets/review-checklist.md` 把脚本覆盖不到的条款过一遍，包括主语与执行者、重复次数、标题判断句、加粗纪律、三段式排比、比喻数量、缩略语首现。
5. 项目约定与本规则冲突时以十八条为准，但项目约定的证据类型标签与要求的风险边界提示照常写。引用的原文、代码、日志、用户原话原样保留，不受本规则约束。

## 边界

规则只约束自己生成的文字。十八条规定的是写法，证据筛选与事实核查不在本技能范围内。
