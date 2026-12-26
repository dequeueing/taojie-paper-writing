#!/usr/bin/env python3
"""Zero-dependency mechanical linter for academic prose drafts (Stage G5).

Checks universal readability signals (long sentences, cliché phrases, trailing
Appendix clauses, inline confidence-interval clutter) plus optional per-project
constraints (word/paragraph budgets, required/forbidden literals, colon/semicolon
bans, and % unit discipline).
"""

import argparse
import re
import sys
from pathlib import Path

DEFAULT_CLICHE_PATTERNS = [
    (r"\bwith\s+[^.;\n]{3,90}\b(?:reported|detailed|provided|shown)\s+in\s+(?:Appendix|§\s*A|Section\s+A)",
     "trailing 'with ... reported in Appendix' clause; split into a standalone active sentence at paragraph end"),
    (r"\bpromising\s+avenues?\s+for\s+future\s+research\b",
     "literary cliché; state the concrete future direction plainly"),
    (r"\blosses\s+intensify\b",
     "ornate verb 'losses intensify'; use plain phrasing such as 'failure rates rise' or 'with higher miss rates'"),
    (r"\bshared\s+blind\s+spots\b|\bpersistent\s+blind\s+spots\b",
     "opaque metaphor 'blind spots'; state the exact failure condition directly"),
    (r"\bspans?\s+zero\b",
     "raw interval mechanic 'spans zero'; state the substantive interpretation (e.g., 'no statistically significant gain')"),
    (r"\bequal-weighted\s+\w+-system\s+average\b",
     "overly wordy qualifier; use 'average' in body prose unless weighting differs across metrics"),
]

INLINE_CI_PATTERN = re.compile(
    r"(?:\b95%\s*CI\b|\[\s*-?\d+(?:\.\d+)?%\s*,\s*-?\d+(?:\.\d+)?%\s*\]|\(\s*-?\d+(?:\.\d+)?%\s+to\s+-?\d+(?:\.\d+)?%\s*\))",
    re.IGNORECASE,
)

RATE_ALT_UNIT_PATTERN = re.compile(
    r"(?<!\w)\d+(?:[.,]\d+)?[\s\-\u2010\u2011]*"
    r"(?:per[\s\-\u2010\u2011]*cent(?:age)?(?:[\s\-\u2010\u2011]+(?:points?|pts?))?|"
    r"percentage\s+points?|p\.?\s*p\.?(?!\w)|(?:个\s*)?百分点)(?!\w)",
    re.IGNORECASE,
)


def nonneg_int(value: str) -> int:
    num = int(value)
    if num < 0:
        raise argparse.ArgumentTypeError("must be a non-negative integer")
    return num


def strip_latex_light(line: str) -> str:
    """Remove full-line LaTeX comments and lightweight display environments for sentence word counts."""
    if line.lstrip().startswith("%"):
        return ""
    # Strip unescaped % comments
    line = re.sub(r"(?<!\\)%.*$", "", line)
    return line


def split_sentences(text: str):
    """Yield (approx_line_number, sentence_text, word_count) across prose paragraphs."""
    cleaned_lines = [strip_latex_light(line) for line in text.splitlines()]
    joined = "\n".join(cleaned_lines)
    # Protect common academic abbreviations before splitting on sentence-ending punctuation.
    protected = re.sub(r"\b(e\.g|i\.e|vs|et\s+al|Fig|Figs|Tab|Eq|Sec|cf)\.", r"\1<DOT>", joined)
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)

    pos = 0
    for match in re.finditer(r"[^.!?\n]+[.!?]?", protected):
        raw = match.group(0).strip()
        start = match.start()
        line_no = joined.count("\n", 0, start) + 1
        pos = match.end()
        if not raw:
            continue
        restored = raw.replace("<DOT>", ".")
        # Skip pure LaTeX structural commands or markdown headings/tables
        if restored.startswith(("\\begin", "\\end", "\\toprule", "\\midrule", "\\bottomrule", "#", "|")):
            continue
        words = restored.split()
        if len(words) >= 4:
            yield line_no, restored, len(words)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="-", help="UTF-8 draft file, or '-' for stdin")
    parser.add_argument("--min-words", type=nonneg_int, help="minimum total whitespace-separated words")
    parser.add_argument("--max-words", type=nonneg_int, help="maximum total whitespace-separated words")
    parser.add_argument("--paragraphs", type=nonneg_int, help="expected number of non-empty paragraphs")
    parser.add_argument("--warn-sentence-words", type=nonneg_int, default=35,
                        help="warn when a sentence exceeds N words (default: 35; 0 disables)")
    parser.add_argument("--max-sentence-words", type=nonneg_int, default=0,
                        help="fail when a sentence exceeds N words (default: 0 = disabled)")
    parser.add_argument("--flag-inline-ci", action="store_true",
                        help="flag inline 95%% confidence interval brackets in narrative prose")
    parser.add_argument("--no-cliche-check", action="store_true",
                        help="disable default checks for trailing Appendix clauses and literary clichés")
    parser.add_argument("--no-colons-semicolons", action="store_true",
                        help="project option: flag ':' and ';' in prose lines (ignoring LaTeX labels/citations/URLs)")
    parser.add_argument("--percent-symbol", action="store_true",
                        help="project option: flag 'percentage points' / 'pp' / 'percent' after numbers")
    parser.add_argument("--keep", action="append", default=[], help="require exact substring (repeatable)")
    parser.add_argument("--avoid", action="append", default=[], help="forbid exact substring (repeatable)")
    parser.add_argument("--mention", action="append", default=[], metavar="LABEL",
                        help="require printed display reference such as 'Table 2' or 'Figure 3' (repeatable)")
    args = parser.parse_args()

    try:
        raw_bytes = sys.stdin.buffer.read() if args.path == "-" else Path(args.path).read_bytes()
        text = raw_bytes.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    words = text.split()
    word_count = len(words)
    paragraphs = [p for p in re.split(r"\n[^\S\n]*\n", text.strip()) if p.strip()]

    errors = []
    warnings = []

    if word_count == 0:
        errors.append("Draft is empty.")
    if args.min_words is not None and word_count < args.min_words:
        errors.append(f"Word count {word_count} is below --min-words {args.min_words} (by {args.min_words - word_count}).")
    if args.max_words is not None and word_count > args.max_words:
        errors.append(f"Word count {word_count} exceeds --max-words {args.max_words} (by {word_count - args.max_words}).")
    if args.paragraphs is not None and len(paragraphs) != args.paragraphs:
        errors.append(f"Expected {args.paragraphs} paragraphs, found {len(paragraphs)}.")

    # Sentence breathability check
    for line_no, sent, wc in split_sentences(text):
        preview = " ".join(sent.split()[:10]) + (" ..." if wc > 10 else "")
        if args.max_sentence_words and wc > args.max_sentence_words:
            errors.append(f"Line {line_no}: sentence has {wc} words (> max {args.max_sentence_words}): {preview!r}")
        elif args.warn_sentence_words and wc > args.warn_sentence_words:
            warnings.append(f"Line {line_no}: long sentence ({wc} words > {args.warn_sentence_words}); consider splitting: {preview!r}")

    # Default cliché & anti-pattern warnings
    if not args.no_cliche_check:
        for pat, advice in DEFAULT_CLICHE_PATTERNS:
            for m in re.finditer(pat, text, flags=re.IGNORECASE):
                ln = text.count("\n", 0, m.start()) + 1
                warnings.append(f"Line {ln}: matched {m.group(0)!r} -> {advice}")

    # Optional inline CI check
    if args.flag_inline_ci:
        for m in INLINE_CI_PATTERN.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            errors.append(f"Line {ln}: inline CI notation {m.group(0)!r} in prose; move CIs to Appendix/table.")

    # Optional colon/semicolon check
    if args.no_colons_semicolons:
        for idx, raw_line in enumerate(text.splitlines(), 1):
            stripped = strip_latex_light(raw_line)
            if not stripped or stripped.lstrip().startswith(("|", "#")):
                continue
            # Remove URLs and standard LaTeX commands like \label{fig:x} or \cite{a}
            scrubbed = re.sub(r"https?://\S+", "", stripped)
            scrubbed = re.sub(r"\\(?:label|ref|autoref|eqref|cite\w*|input|includegraphics)\{[^{}]*\}", "", scrubbed)
            if ":" in scrubbed or ";" in scrubbed:
                errors.append(f"Line {idx}: found ':' or ';' under --no-colons-semicolons: {stripped.strip()!r}")

    # Optional % unit check
    if args.percent_symbol:
        for m in RATE_ALT_UNIT_PATTERN.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            errors.append(f"Line {ln}: rate unit {m.group(0)!r}; use '%' consistently and specify subtraction direction.")

    # Required display mentions
    if args.mention:
        norm_blocks = [re.sub(r"[\s~]+", " ", b) for b in paragraphs]
        for label in args.mention:
            target = re.sub(r"[\s~]+", " ", label.strip())
            rx = re.compile(r"(?<!\w)" + re.escape(target) + r"(?!\w|[.]\d)")
            if not any(rx.search(b) for b in norm_blocks):
                errors.append(f"Missing required display mention {label!r}.")

    # Exact substring keep / avoid
    for needle in args.keep:
        if needle not in text:
            errors.append(f"Missing required literal {needle!r}.")
    for needle in args.avoid:
        if needle in text:
            lines = [str(i) for i, line in enumerate(text.splitlines(), 1) if needle in line]
            errors.append(f"Found forbidden literal {needle!r} on line(s) {', '.join(lines)}.")

    print(f"Summary: {word_count} words, {len(paragraphs)} paragraph(s), {len(warnings)} warning(s), {len(errors)} error(s).")
    for w in warnings:
        print(f"[WARN] {w}", file=sys.stderr)
    for e in errors:
        print(f"[ERROR] {e}", file=sys.stderr)

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
