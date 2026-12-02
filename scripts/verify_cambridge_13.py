# Direct cross-check of all 8 Cambridge 13 test JSONs against official answer keys (Pages 118-125)
import json
import os
import re

BOOK_KEYS = {
    "test-43-listening": {
        1: "choose", 2: "private", 3: "20", 4: "healthy", 5: "bones",
        6: "lecture", 7: "Arretsa", 8: "vegetarian", 9: "market", 10: "knife",
        11: "B", 12: "C", 13: "B", 14: "E", 15: "D", 16: "B", 17: "G", 18: "C", 19: "H", 20: "I",
        21: "A", 22: "C", 23: "B", 24: "C", 25: "B", 26: "G", 27: "C", 28: "H", 29: "A", 30: "E",
        31: "crow", 32: "cliffs", 33: "speed", 34: "brain", 35: "food",
        36: "behaviour", 37: "new", 38: "stress", 39: "tail", 40: "permanent",
    },
    "test-43-reading": {
        1: "update", 2: "environment", 3: "captain", 4: "films", 5: "season",
        6: "accommodation", 7: "blog", 8: "FALSE", 9: "NOT GIVEN", 10: "FALSE",
        11: "TRUE", 12: "NOT GIVEN", 13: "TRUE",
        14: "iv", 15: "vi", 16: "i", 17: "v", 18: "viii", 19: "iii",
        20: "E", 21: "B", 22: "D", 23: "A", 24: "focus", 25: "pleasure", 26: "curiosity",
        27: "B", 28: "C", 29: "C", 30: "D", 31: "A", 32: "D", 33: "A", 34: "E", 35: "C", 36: "G", 37: "B",
        38: "YES", 39: "NOT GIVEN", 40: "NO",
    },
    "test-44-listening": {
        1: "races", 2: "insurance", 3: "Jerriz", 4: "25", 5: "stadium",
        6: "park", 7: "coffee", 8: "leader", 9: "route", 10: "lights",
        11: "C", 12: "B", 13: "C", 14: "B", 15: "B", 16: "A", 17: "C", 18: "E", 19: "B", 20: "D",
        21: "B", 22: "A", 23: "C", 24: "C", 25: "A", 26: "A", 27: "C", 28: "D", 29: "G", 30: "B",
        31: "location", 32: "world", 33: "personal", 34: "attention", 35: "name",
        36: "network", 37: "frequency", 38: "colour", 39: "brain", 40: "self",
    },
    "test-44-reading": {
        1: "oils", 2: "friendship", 3: "funerals", 4: "wealth", 5: "indigestion",
        6: "India", 7: "camels", 8: "Alexandria", 9: "Venice", 10: "TRUE",
        11: "FALSE", 12: "NOT GIVEN", 13: "FALSE",
        14: "B", 15: "F", 16: "B", 17: "E", 18: "A", 19: "B", 20: "C",
        21: "animals", 22: "childbirth", 23: "placebo", 24: "game", 25: "strangers", 26: "names",
        27: "D", 28: "C", 29: "A", 30: "D", 31: "D", 32: "D", 33: "C", 34: "B", 35: "A", 36: "C",
        37: "A", 38: "B", 39: "C", 40: "D",
    },
    "test-45-listening": {
        1: "850", 2: "bike", 3: "parking", 4: "30", 5: "weekend",
        6: "cinema", 7: "hospital", 8: "dentist", 9: "Thursday", 10: "café",
        11: "F", 12: "D", 13: "A", 14: "B", 15: "C", 16: "G", 17: "B", 18: "C", 19: "B", 20: "D",
        21: "C", 22: "A", 23: "A", 24: "B", 25: "C", 26: "F", 27: "H", 28: "D", 29: "A", 30: "E",
        31: "tongue", 32: "plants", 33: "snakes", 34: "sky", 35: "partner",
        36: "contact", 37: "protection", 38: "tail", 39: "steps", 40: "injury",
    },
    "test-45-reading": {
        1: "furniture", 2: "sugar", 3: "ropes", 4: "charcoal", 5: "bowls",
        6: "hormones", 7: "cosmetics", 8: "dynamite", 9: "FALSE", 10: "FALSE",
        11: "NOT GIVEN", 12: "TRUE", 13: "NOT GIVEN",
        14: "B", 15: "C", 16: "A", 17: "B", 18: "recording devices", 19: "fathers",
        20: "bridge hypothesis", 21: "repertoire", 22: "vests", 23: "vocabulary", 24: "F", 25: "A", 26: "E",
        27: "C", 28: "H", 29: "A", 30: "B", 31: "D", 32: "shells", 33: "lake", 34: "rainfall", 35: "grains",
        36: "pottery", 37: "B", 38: "A", 39: "D", 40: "C",
    },
    "test-46-listening": {
        1: "Finance", 2: "Maths", 3: "business", 4: "17", 5: "holiday",
        6: "college", 7: "location", 8: "jeans", 9: "late", 10: "smile",
        11: "A", 12: "B", 13: "A", 14: "C", 15: "A", 16: "B", 17: "B", 18: "D", 19: "A", 20: "E",
        21: "A", 22: "A", 23: "C", 24: "C", 25: "B", 26: "A", 27: "B", 28: "C", 29: "D", 30: "E",
        31: "destruction", 32: "universities", 33: "political", 34: "port", 35: "slaves",
        36: "taxation", 37: "sugar", 38: "tea", 39: "transportation", 40: "night",
    },
    "test-46-reading": {
        1: "FALSE", 2: "FALSE", 3: "TRUE", 4: "TRUE", 5: "FALSE", 6: "TRUE", 7: "NOT GIVEN", 8: "TRUE",
        9: "wool", 10: "navigator", 11: "gale", 12: "training", 13: "fire",
        14: "minerals", 15: "carbon", 16: "water", 17: "agriculture",
        18: "C", 19: "E", 20: "A", 21: "D", 22: "E", 23: "C", 24: "F", 25: "G", 26: "F",
        27: "D", 28: "A", 29: "B", 30: "F", 31: "B", 32: "G", 33: "E", 34: "A",
        35: "YES", 36: "NOT GIVEN", 37: "NO", 38: "NOT GIVEN", 39: "YES", 40: "NO",
    },
}

WATERMARK_RE = re.compile(r"guixue|ielts-share|400-6236-898|Kho tài liệu", re.IGNORECASE)


def check_all():
    errors = 0
    total_q = 0
    for slug, expected_keys in BOOK_KEYS.items():
        json_path = os.path.join("data", "tests", f"{slug}.json")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        for part in data["parts"]:
            if WATERMARK_RE.search(part.get("content", "")):
                print(f"[{slug}] Watermark found in part {part['title']}!")
                errors += 1

        q_dict = {}
        for part in data["parts"]:
            for q in part["questions"]:
                q_dict[q["number"]] = q

        for num, exp_ans in expected_keys.items():
            total_q += 1
            if num not in q_dict:
                print(f"[{slug}] Missing Q{num}")
                errors += 1
                continue

            q = q_dict[num]
            actual_ans = str(q.get("correctAnswer", "")).strip().lower()
            exp_ans_lower = str(exp_ans).strip().lower()
            acceptable = [str(a).strip().lower() for a in q.get("acceptableAnswers", [])]

            def clean(s):
                return s.replace("(", "").replace(")", "").strip()

            if actual_ans != exp_ans_lower and exp_ans_lower not in acceptable and clean(actual_ans) != clean(exp_ans_lower):
                print(f"[{slug}] Q{num} mismatch! Expected: {exp_ans}, Actual: {q.get('correctAnswer')}")
                errors += 1

    print(f"\nChecked {total_q} questions across 8 tests.")
    if errors == 0:
        print(">>> ALL 320 ANSWERS MATCH THE OFFICIAL BOOK KEYS 100%! ZERO DISCREPANCIES! <<<")
    else:
        print(f"Encountered {errors} mismatches.")
        exit(1)


if __name__ == "__main__":
    check_all()
