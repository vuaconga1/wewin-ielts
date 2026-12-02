"""Helper utilities for building Cambridge 13 test JSONs from local line-by-line OCR output."""
import re
from pathlib import Path

LINES_OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_13_split" / "Cambridge_13_Lines_OCR.txt"

WATERMARK_PATTERNS = [
    re.compile(r"ielts-share\.com", re.IGNORECASE),
    re.compile(r"Kho\s+t.*IELTS.*cao", re.IGNORECASE),
    re.compile(r"^\s*Test\s+[1-4]\s*$", re.IGNORECASE),
    re.compile(r"^\s*(READING|LISTENING|Reading|Listening)\s*$"),
    re.compile(r"^\s*READING\s+PASSAGE\s+[1-3]\s*$", re.IGNORECASE),
    re.compile(r"^\s*You\s+should\s+spend\s+about\s+20\s+minutes", re.IGNORECASE),
    re.compile(r"^\s*Passage\s+[1-3]\s+(below|on\s+pages)", re.IGNORECASE),
    re.compile(r"^\s*\d{1,3}\s*$"),
    re.compile(r"guixue\.com", re.IGNORECASE),
    re.compile(r"400[-–]6236[-–]898"),
]


def load_ocr_lines() -> dict[int, list[str]]:
    text = LINES_OCR_PATH.read_text(encoding="utf-8")
    pages: dict[int, list[str]] = {}
    for chunk in text.split("===== PAGE page_")[1:]:
        raw_lines = chunk.splitlines()
        pnum = int(raw_lines[0].replace(" =====", "").strip())
        cleaned: list[str] = []
        for line in raw_lines[1:]:
            s = line.strip()
            if not s:
                continue
            if any(pat.search(s) for pat in WATERMARK_PATTERNS):
                continue
            # Also strip trailing/embedded guixue or Chinese watermark chars
            s = re.sub(r"[\u4e00-\u9fff]+", "", s).strip()
            if s:
                cleaned.append(s)
        pages[pnum] = cleaned
    return pages


def build_passage(
    pages: dict[int, list[str]],
    page_nums: list[int],
    para_starts: list[str],
    replacements: list[tuple[str, str]] | None = None,
    skip_exact: set[str] | None = None,
) -> str:
    lines: list[str] = []
    for p in page_nums:
        for line in pages.get(p, []):
            if skip_exact and line in skip_exact:
                continue
            lines.append(line)

    paras: list[str] = []
    cur: list[str] = []
    for line in lines:
        if any(line.startswith(ps) for ps in para_starts) and cur:
            paras.append(_join_lines(cur))
            cur = [line]
        else:
            cur.append(line)
    if cur:
        paras.append(_join_lines(cur))

    result = "\n\n".join(paras)
    if replacements:
        for old, new in replacements:
            result = result.replace(old, new)
    return result


def _join_lines(lines: list[str]) -> str:
    out = ""
    for line in lines:
        if not out:
            out = line
        elif out.endswith("-") and not out.endswith(" -") and not out.endswith("–"):
            out = out[:-1] + line
        else:
            out = out + " " + line
    return re.sub(r"\s+", " ", out).strip()


def tfng_options() -> list[dict[str, str]]:
    return [
        {"label": "TRUE", "text": "TRUE"},
        {"label": "FALSE", "text": "FALSE"},
        {"label": "NOT GIVEN", "text": "NOT GIVEN"},
    ]


def ynng_options() -> list[dict[str, str]]:
    return [
        {"label": "YES", "text": "YES"},
        {"label": "NO", "text": "NO"},
        {"label": "NOT GIVEN", "text": "NOT GIVEN"},
    ]


def letter_options(letters: str, prefix: str = "") -> list[dict[str, str]]:
    return [{"label": ch, "text": f"{prefix}{ch}" if prefix else ch} for ch in letters]


def clean_question_text(
    pages: dict[int, list[str]],
    page_nums: list[int],
    replacements: list[tuple[str, str]] | None = None,
) -> str:
    lines: list[str] = []
    for p in page_nums:
        lines.extend(pages.get(p, []))
    txt = "\n".join(lines)
    if replacements:
        for old, new in replacements:
            txt = txt.replace(old, new)
    # Normalize dotted blanks like "1 ......." or "1 . . ." to "1 ..............."
    txt = re.sub(r"(\b\d{1,2})\s*(?:\.\s*){4,}", r"\1 ............... ", txt)
    txt = re.sub(r" +", " ", txt)
    return txt.strip()


def make_gap_questions(
    q_nums: list[int],
    stems: dict[int, str],
    answers: dict[int, str],
    acceptable_map: dict[int, list[str]] | None = None,
) -> list[dict]:
    out = []
    for n in q_nums:
        q: dict = {
            "number": n,
            "order": n - 1,
            "type": "GAP_FILL",
            "content": {"stem": stems[n], "blank": True},
            "correctAnswer": answers[n],
        }
        if acceptable_map and n in acceptable_map:
            q["acceptableAnswers"] = acceptable_map[n]
        out.append(q)
    return out


def parse_numbered_items(text: str, q_nums: list[int]) -> dict[int, str]:
    """Extract numbered question stems from cleaned OCR text."""
    # Join lines that wrap mid-sentence, keeping lines starting with number or option or Questions
    lines = text.splitlines()
    items: dict[int, str] = {}
    cur_num: int | None = None
    cur_parts: list[str] = []
    q_set = set(q_nums)
    for line in lines:
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^(\d{1,2})\s+(.+)$", s)
        if m and int(m.group(1)) in q_set:
            if cur_num is not None:
                items[cur_num] = " ".join(cur_parts).strip()
            cur_num = int(m.group(1))
            cur_parts = [m.group(2).strip()]
        elif re.match(r"^(Questions?\s+\d|[A-H]\s+|List of )", s):
            if cur_num is not None:
                items[cur_num] = " ".join(cur_parts).strip()
                cur_num = None
                cur_parts = []
        elif cur_num is not None:
            cur_parts.append(s)
    if cur_num is not None:
        items[cur_num] = " ".join(cur_parts).strip()
    return items


def parse_mcq_questions(
    text: str,
    q_nums: list[int],
    answers: dict[int, str],
    opt_letters: str = "ABCD",
) -> list[dict]:
    """Parse numbered MCQ questions with A/B/C(/D) options from cleaned OCR text."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    q_set = set(q_nums)
    out = []
    idx = 0
    # Build per-question blocks
    blocks: dict[int, list[str]] = {}
    cur_num: int | None = None
    for line in lines:
        m = re.match(r"^(\d{1,2})\s+(.+)$", line)
        if m and int(m.group(1)) in q_set:
            cur_num = int(m.group(1))
            blocks[cur_num] = [m.group(2).strip()]
        elif cur_num is not None:
            if re.match(r"^Questions?\s+\d", line):
                cur_num = None
            else:
                blocks[cur_num].append(line)

    for n in q_nums:
        blines = blocks.get(n, [])
        stem_parts: list[str] = []
        opts: list[dict[str, str]] = []
        cur_opt: str | None = None
        cur_opt_parts: list[str] = []
        for bl in blines:
            om = re.match(rf"^([{opt_letters}])\s+(.+)$", bl)
            if om:
                if cur_opt is not None:
                    opts.append({"label": cur_opt, "text": " ".join(cur_opt_parts).strip()})
                cur_opt = om.group(1)
                cur_opt_parts = [om.group(2).strip()]
            elif cur_opt is not None:
                cur_opt_parts.append(bl)
            else:
                stem_parts.append(bl)
        if cur_opt is not None:
            opts.append({"label": cur_opt, "text": " ".join(cur_opt_parts).strip()})
        out.append({
            "number": n,
            "order": n - 1,
            "type": "MULTIPLE_CHOICE",
            "content": {"stem": " ".join(stem_parts).strip(), "options": opts},
            "correctAnswer": answers[n],
        })
    return out


def parse_choice_bank(text: str, letters: str) -> list[dict[str, str]]:
    """Parse A ... B ... option bank from cleaned OCR text."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    opts: list[dict[str, str]] = []
    cur_l: str | None = None
    cur_parts: list[str] = []
    for line in lines:
        m = re.match(rf"^([{letters}])\s+(.+)$", line)
        if m:
            if cur_l is not None:
                opts.append({"label": cur_l, "text": " ".join(cur_parts).strip()})
            cur_l = m.group(1)
            cur_parts = [m.group(2).strip()]
        elif cur_l is not None:
            if re.match(r"^(\d{1,2}\s+|Questions?\s+\d)", line):
                opts.append({"label": cur_l, "text": " ".join(cur_parts).strip()})
                cur_l = None
                cur_parts = []
            else:
                cur_parts.append(line)
    if cur_l is not None:
        opts.append({"label": cur_l, "text": " ".join(cur_parts).strip()})
    return opts
