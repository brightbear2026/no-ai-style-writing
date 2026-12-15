#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""去 AI 化写作红线门禁。

按《写作与表达红线》十八章扫描中文文稿，报告命中位置并给出退出码。

用法：
  python3 lint_redlines.py 草稿.md
  python3 lint_redlines.py --html 页面.html
  python3 lint_redlines.py -r docs/
  python3 lint_redlines.py --strict 草稿.md

退出码：0 无硬禁命中，1 有硬禁命中（--strict 下待审命中也算），2 用法或读取错误。
只依赖标准库，Python 3.8 以上。
"""
import argparse
import html
import os
import re
import sys

# (条号, 名称, 正则, 级别)。级别 hard 为硬禁，review 为待审，待审项要看语境由人决定。
RULES = [
    ('01', '比喻性商务词', r'抓手|护城河|重中之重|主战场|命脉|核心引擎', 'hard'),
    ('01', '闭环（看语境）', r'闭环', 'review'),
    ('02', '书面腔硬词', r'旨在|予以|加以|赋能|助力|彰显|深度融合|全方位|多维度', 'hard'),
    ('02', '进行或实施作动词外壳（看语境）', r'进行|实施', 'review'),
    ('03', '抽象副词', r'适当地|有效地|充分地|合理地|灵活地', 'hard'),
    ('04', '无证据套话', r'众所周知|毫无疑问|必将|彻底改变|颠覆一切|市场前景无限|具有重大意义', 'hard'),
    ('05', '符号拼接', r'[＝×＋｜→]', 'hard'),
    ('05', '间隔号（看语境）', r'·', 'review'),
    ('07', '冗长句式', r'可以进行|能够实现|需要指出的是|某种意义上|总的来说', 'hard'),
    ('08', '分号', r'[；;]', 'hard'),
    ('08', '破折号', r'——|—', 'hard'),
    ('08', '空洞连接词', r'然而|此外|与此同时|总之|综上|值得注意的是|换言之|值得一提的是', 'hard'),
    ('09', '时间词需带日期（看语境）', r'目前|当前|最新', 'review'),
    ('10', '页码指代（看语境）', r'第\s*\d+\s*页', 'review'),
    ('13', '元叙述', r'一句话结论|注意：|说明：|这一节看什么|与上一页|本材料|源稿|原图|revnote|怎么看', 'hard'),
    ('13', '描述图面的方位词（看语境）', r'左边|右边|上半|下半', 'review'),
    ('16', '防御句式', r'不等于|不代表|并不意味着|并非|而是|不涉及|不以.{0,8}为目标', 'hard'),
]

QUOTE = re.compile(r'「[^」]*」|“[^”]*”')
SKIP_HTML = re.compile(r'<(svg|style|script|pre|code|blockquote)\b.*?</\1\s*>', re.S | re.I)
HTML_COMMENT = re.compile(r'<!--.*?-->', re.S)
BLOCK_END = re.compile(
    r'</(?:p|li|h[1-6]|td|th|dd|dt|div|summary|figcaption|caption|tr|section|article|header|footer)>|<br\s*/?>',
    re.I)
TEXT_SUFFIXES = {'.md', '.markdown', '.txt', '.rst', '.html', '.htm'}


def html_to_lines(text):
    """剥掉标签，把块级结束标签换成换行，使每行大致对应一个文本块。"""
    text = HTML_COMMENT.sub(' ', text)
    text = SKIP_HTML.sub(' ', text)
    text = BLOCK_END.sub('\n', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = html.unescape(text)
    return [re.sub(r'[ \t　]+', ' ', ln).strip() for ln in text.split('\n')]


def md_to_lines(text):
    """跳过围栏代码块与引用块，把行内代码替换成等长空格，保留原始行号。"""
    out = []
    in_fence = False
    for ln in text.split('\n'):
        s = ln.strip()
        if s.startswith('```') or s.startswith('~~~'):
            in_fence = not in_fence
            out.append('')
            continue
        if in_fence or s.startswith('>'):
            out.append('')
            continue
        out.append(re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), ln))
    return out


def looks_like_html(path, text, forced):
    if forced:
        return True
    if os.path.splitext(path)[1].lower() in {'.html', '.htm'}:
        return True
    head = text.lstrip()[:200].lower()
    return head.startswith('<!doctype') or head.startswith('<html')


def scan(lines, context, no_quote_exempt):
    hits = []
    for i, ln in enumerate(lines, 1):
        if not ln:
            continue
        spans = [] if no_quote_exempt else [(m.start(), m.end()) for m in QUOTE.finditer(ln)]
        for num, name, pat, level in RULES:
            for m in re.finditer(pat, ln):
                if any(a <= m.start() < b for a, b in spans):
                    continue
                ctx = ln[max(0, m.start() - context): m.end() + context]
                hits.append((level, num, name, i, m.group(0), ctx))
    return hits


def collect(paths, recursive):
    files = []
    for p in paths:
        if os.path.isdir(p):
            if recursive:
                for root, dirs, names in os.walk(p):
                    dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
                    for n in sorted(names):
                        if os.path.splitext(n)[1].lower() in TEXT_SUFFIXES:
                            files.append(os.path.join(root, n))
            else:
                print(f'[跳过] 目录需加 -r 才递归：{p}', file=sys.stderr)
        elif os.path.isfile(p):
            files.append(p)
        else:
            print(f'[找不到] {p}', file=sys.stderr)
    return files


def main(argv=None):
    ap = argparse.ArgumentParser(description='去 AI 化写作红线门禁，按十八章扫描中文文稿。')
    ap.add_argument('paths', nargs='+', help='文件或目录')
    ap.add_argument('-r', '--recursive', action='store_true', help='递归扫描目录')
    ap.add_argument('--html', action='store_true', help='强制按 HTML 处理')
    ap.add_argument('--context', type=int, default=30, help='命中上下文字符数，默认 30')
    ap.add_argument('--strict', action='store_true', help='待审命中也返回退出码 1')
    ap.add_argument('--hard-only', action='store_true', help='只显示硬禁命中')
    ap.add_argument('--no-quote-exempt', action='store_true', help='引号内的提及也计为命中')
    ap.add_argument('--quiet', action='store_true', help='只输出汇总')
    args = ap.parse_args(argv)

    files = collect(args.paths, args.recursive)
    if not files:
        print('没有可扫描的文件', file=sys.stderr)
        return 2

    total_hard = total_review = 0
    for f in files:
        try:
            with open(f, encoding='utf-8', errors='replace') as fh:
                text = fh.read()
        except OSError as e:
            print(f'[读取失败] {f}: {e}', file=sys.stderr)
            continue
        lines = html_to_lines(text) if looks_like_html(f, text, args.html) else md_to_lines(text)
        hits = scan(lines, args.context, args.no_quote_exempt)
        hard = [h for h in hits if h[0] == 'hard']
        review = [h for h in hits if h[0] == 'review']
        total_hard += len(hard)
        total_review += len(review)
        if args.quiet:
            continue
        if not hits:
            print(f'[通过] {f}')
            continue
        print(f'== {f}  硬禁 {len(hard)}  待审 {len(review)}')
        for level, num, name, i, mt, ctx in hits:
            if level == 'review' and args.hard_only:
                continue
            tag = '硬禁' if level == 'hard' else '待审'
            print(f'  [{tag} {num} {name}] L{i} <{mt}> …{ctx}…')

    print(f'TOTAL 硬禁 {total_hard} 待审 {total_review}')
    if total_hard:
        return 1
    if args.strict and total_review:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
