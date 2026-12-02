"""Shared helpers for building clean Cambridge 14 & 15 test JSONs (all 4 skills)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_TESTS = ROOT / "data" / "tests"

G = "..............."


def load_ocr_pages(ocr_path: Path) -> dict[int, list[str]]:
    """Parse OCR lines file into a page_number -> stripped lines mapping."""
    text = ocr_path.read_text(encoding="utf-8")
    pages: dict[int, list[str]] = {}
    for chunk in text.split("===== PAGE page_")[1:]:
        raw = chunk.splitlines()
        pnum = int(raw[0].replace(" =====", "").strip())
        pages[pnum] = [ln.strip() for ln in raw[1:] if ln.strip()]
    return pages


def _join_wrapped(lines: list[str]) -> str:
    out = ""
    for line in lines:
        if not out:
            out = line
        elif out.endswith("-") and not out.endswith(" -") and not out.endswith("–"):
            out = out[:-1] + line
        else:
            out = f"{out} {line}"
    return re.sub(r"\s+", " ", out).strip()


def build_clean_passage(
    pages: dict[int, list[str]],
    page_nums: list[int],
    para_starts: list[str],
    *,
    skip_patterns: list[re.Pattern[str]] | None = None,
    replacements: list[tuple[str, str]] | None = None,
    pre_filter: list[str] | None = None,
) -> str:
    """Reconstruct paragraph-broken Reading passage text from OCR pages."""
    lines: list[str] = []
    for p in page_nums:
        for line in pages.get(p, []):
            if pre_filter and line in pre_filter:
                continue
            if skip_patterns and any(pat.search(line) for pat in skip_patterns):
                continue
            lines.append(line)

    paras: list[str] = []
    cur: list[str] = []
    for line in lines:
        if any(line.startswith(ps) for ps in para_starts) and cur:
            paras.append(_join_wrapped(cur))
            cur = [line]
        else:
            cur.append(line)
    if cur:
        paras.append(_join_wrapped(cur))

    result = "\n\n".join(paras)
    if replacements:
        for old, new in replacements:
            result = result.replace(old, new)
    return result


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


def option_list(pairs: list[tuple[str, str]]) -> list[dict[str, str]]:
    return [{"label": k, "text": v} for k, v in pairs]


def section_options(letters: str, prefix: str = "Section ") -> list[dict[str, str]]:
    return [{"label": ch, "text": f"{prefix}{ch}" if prefix else ch} for ch in letters]


def gap(
    number: int,
    order: int,
    stem: str,
    answer: str,
    acceptable: list[str] | None = None,
) -> dict[str, Any]:
    q: dict[str, Any] = {
        "number": number,
        "order": order,
        "type": "GAP_FILL",
        "content": {"stem": stem, "blank": True},
        "correctAnswer": answer,
    }
    if acceptable:
        q["acceptableAnswers"] = acceptable
    return q


def mcq(
    number: int,
    order: int,
    stem: str,
    options: list[dict[str, str]],
    answer: str,
) -> dict[str, Any]:
    return {
        "number": number,
        "order": order,
        "type": "MULTIPLE_CHOICE",
        "content": {"stem": stem, "options": options},
        "correctAnswer": answer,
    }


def matching(
    number: int,
    order: int,
    stem: str,
    options: list[dict[str, str]],
    answer: str,
    *,
    variant: str | None = None,
) -> dict[str, Any]:
    content: dict[str, Any] = {"stem": stem, "options": options}
    if variant:
        content["variant"] = variant
    return {
        "number": number,
        "order": order,
        "type": "MATCHING",
        "content": content,
        "correctAnswer": answer,
    }


def tfng(number: int, order: int, stem: str, answer: str) -> dict[str, Any]:
    return {
        "number": number,
        "order": order,
        "type": "TRUE_FALSE_NG",
        "content": {"stem": stem, "options": tfng_options()},
        "correctAnswer": answer,
    }


def ynng(number: int, order: int, stem: str, answer: str) -> dict[str, Any]:
    return {
        "number": number,
        "order": order,
        "type": "TRUE_FALSE_NG",
        "content": {"stem": stem, "options": ynng_options()},
        "correctAnswer": answer,
    }


def choose_two(
    num1: int,
    order1: int,
    stem: str,
    options: list[dict[str, str]],
    ans1: str,
    ans2: str,
) -> list[dict[str, Any]]:
    """Build canonical Choose TWO pair (lead with covers + pairedFrom satellite)."""
    pair = [ans1, ans2]
    return [
        {
            "number": num1,
            "order": order1,
            "type": "MULTIPLE_CHOICE",
            "content": {
                "stem": stem,
                "options": options,
                "selectCount": 2,
                "covers": [num1, num1 + 1],
            },
            "correctAnswer": ans1,
            "acceptableAnswers": pair,
        },
        {
            "number": num1 + 1,
            "order": order1 + 1,
            "type": "MULTIPLE_CHOICE",
            "content": {
                "stem": "",
                "pairedFrom": num1,
            },
            "correctAnswer": ans2,
            "acceptableAnswers": pair,
        },
    ]


def map_label(
    number: int,
    order: int,
    place: str,
    image_url: str,
    answer: str,
    variant: str = "MAP_LABELING",
) -> dict[str, Any]:
    return {
        "number": number,
        "order": order,
        "type": "MAP_LABELING",
        "mediaUrl": image_url,
        "content": {
            "stem": f"{place} _____",
            "blank": True,
            "variant": variant,
            "imageUrl": image_url,
        },
        "correctAnswer": answer,
    }


def build_listening_test(
    test_num: int,
    book: int,
    book_test: int,
    parts: list[dict[str, Any]],
) -> dict[str, Any]:
    audio_files = [f"/uploads/audio/test-{test_num}-section-{i}.m4a" for i in range(1, 5)]
    for i, part in enumerate(parts):
        meta = dict(part.get("meta") or {})
        meta["audioUrl"] = audio_files[i]
        part["meta"] = meta
        part["order"] = i
        # Normalize question order 0-based within part
        for qi, q in enumerate(part["questions"]):
            q["order"] = qi
    return {
        "title": f"Test {test_num}.C{book}.{book_test:02d} - Listening",
        "slug": f"test-{test_num}-listening",
        "skill": "LISTENING",
        "examType": "ACADEMIC",
        "timeLimitMinutes": 40,
        "tags": ["#IELTS Academic", "#Listening", f"#Cambridge {book}"],
        "description": f"IELTS {book} Academic Practice Test {book_test} - Listening",
        "audioFiles": audio_files,
        "parts": parts,
    }


def build_reading_test(
    test_num: int,
    book: int,
    book_test: int,
    parts: list[dict[str, Any]],
) -> dict[str, Any]:
    for i, part in enumerate(parts):
        part["order"] = i
        part.setdefault("meta", {})
        for qi, q in enumerate(part["questions"]):
            q["order"] = qi
    return {
        "title": f"Test {test_num}.C{book}.{book_test:02d} - Reading",
        "slug": f"test-{test_num}-reading",
        "skill": "READING",
        "examType": "ACADEMIC",
        "timeLimitMinutes": 60,
        "tags": ["#IELTS Academic", "#Reading", f"#Cambridge {book}"],
        "description": f"IELTS {book} Academic Practice Test {book_test} - Reading",
        "parts": parts,
    }


def build_writing_test(
    test_num: int,
    book: int,
    book_test: int,
    task1_stem: str,
    task2_stem: str,
) -> dict[str, Any]:
    img = f"/uploads/writing/test-{test_num}-writing-task1.png"
    preamble = (
        f"IELTS ACADEMIC WRITING PRACTICE TEST {test_num}\n\n"
        "TIME ALLOWED: 60 minutes\n"
        "INSTRUCTIONS TO CANDIDATES: You must answer both Task 1 and Task 2."
    )
    return {
        "title": f"Test {test_num}.C{book}.{book_test:02d} - Writing",
        "slug": f"test-{test_num}-writing",
        "skill": "WRITING",
        "examType": "ACADEMIC",
        "timeLimitMinutes": 60,
        "tags": ["#IELTS Academic", "#Writing", f"#Cambridge {book}"],
        "description": f"IELTS Academic Writing practice test {test_num} (Task 1 · Task 2).",
        "parts": [
            {
                "title": "Task 1",
                "order": 0,
                "content": task1_stem,
                "meta": {"preamble": preamble, "imageUrl": img},
                "questions": [
                    {
                        "number": 1,
                        "order": 0,
                        "type": "ESSAY",
                        "content": {"stem": task1_stem, "minWords": 150, "imageUrl": img},
                        "mediaUrl": img,
                    }
                ],
            },
            {
                "title": "Task 2",
                "order": 1,
                "content": task2_stem,
                "meta": {},
                "questions": [
                    {
                        "number": 2,
                        "order": 0,
                        "type": "ESSAY",
                        "content": {"stem": task2_stem, "minWords": 250},
                    }
                ],
            },
        ],
    }


def build_speaking_test(
    test_num: int,
    book: int,
    book_test: int,
    part1_topic: str,
    part1_questions: list[str],
    part2_stem: str,
    part3_groups: list[tuple[str, list[str]]],
) -> dict[str, Any]:
    qnum = 1
    p1_qs: list[dict[str, Any]] = []
    for idx, qtext in enumerate(part1_questions):
        p1_qs.append({
            "number": qnum,
            "order": idx,
            "type": "SPEAKING_PROMPT",
            "content": {"stem": qtext, "topic": part1_topic, "speakingPart": 1},
        })
        qnum += 1

    p2_qs = [
        {
            "number": qnum,
            "order": 0,
            "type": "SPEAKING_PROMPT",
            "content": {"stem": part2_stem, "speakingPart": 2},
        }
    ]
    qnum += 1

    p3_qs: list[dict[str, Any]] = []
    p3_idx = 0
    for topic, qlist in part3_groups:
        for qtext in qlist:
            p3_qs.append({
                "number": qnum,
                "order": p3_idx,
                "type": "SPEAKING_PROMPT",
                "content": {"stem": qtext, "topic": topic, "speakingPart": 3},
            })
            qnum += 1
            p3_idx += 1

    return {
        "title": f"Test {test_num}.C{book}.{book_test:02d} - Speaking",
        "slug": f"test-{test_num}-speaking",
        "skill": "SPEAKING",
        "examType": "ACADEMIC",
        "timeLimitMinutes": 15,
        "tags": ["#IELTS Academic", "#Speaking", f"#Cambridge {book}"],
        "description": f"IELTS Academic Speaking practice test {test_num} (Part 1 · Part 2 · Part 3).",
        "parts": [
            {"title": "Part 1", "order": 0, "questions": p1_qs},
            {"title": "Part 2", "order": 1, "questions": p2_qs},
            {"title": "Part 3", "order": 2, "questions": p3_qs},
        ],
    }


def write_test_json(payload: dict[str, Any]) -> Path:
    DATA_TESTS.mkdir(parents=True, exist_ok=True)
    out = DATA_TESTS / f"{payload['slug']}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def verify_lr_integrity(test_payload: dict[str, Any], expected_keys: dict[int, str]) -> None:
    """Assert Q1..Q40 contiguous numbers, option validity, and exact match to official keys."""
    seen: list[int] = []
    for part in test_payload["parts"]:
        for qi, q in enumerate(part["questions"]):
            assert q["order"] == qi, f"{test_payload['slug']} part {part['order']} q{q['number']} order {q['order']} != {qi}"
            n = q["number"]
            seen.append(n)
            ans = q.get("correctAnswer")
            assert ans == expected_keys[n], f"{test_payload['slug']} Q{n}: got {ans!r}, expected {expected_keys[n]!r}"
            opts = q.get("content", {}).get("options")
            if opts:
                labels = {o["label"] for o in opts}
                assert ans in labels, f"{test_payload['slug']} Q{n}: ans {ans!r} not in {labels}"
                if q.get("acceptableAnswers") and q["type"] == "MULTIPLE_CHOICE":
                    for a in q["acceptableAnswers"]:
                        assert a in labels, f"{test_payload['slug']} Q{n}: alt {a!r} not in {labels}"
    assert seen == list(range(1, 41)), f"{test_payload['slug']} numbers mismatch: {seen}"
