# Build and format Cambridge 13 test JSONs into data/tests/
import sys
import json
import os
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.cambridge_13_t1 import get_test_43
from scripts.cambridge_13_t2_listening import get_test_44_listening
from scripts.cambridge_13_t2_reading import get_test_44_reading
from scripts.cambridge_13_t3_listening import get_test_45_listening
from scripts.cambridge_13_t3_reading import get_test_45_reading
from scripts.cambridge_13_t4_listening import get_test_46_listening
from scripts.cambridge_13_t4_reading import get_test_46_reading


def build_all():
    os.makedirs("data/tests", exist_ok=True)
    all_tests = []
    all_tests.extend(get_test_43())
    all_tests.append(get_test_44_listening())
    all_tests.append(get_test_44_reading())
    all_tests.append(get_test_45_listening())
    all_tests.append(get_test_45_reading())
    all_tests.append(get_test_46_listening())
    all_tests.append(get_test_46_reading())

    now_iso = datetime.now(timezone.utc).isoformat()

    for test in all_tests:
        test["examType"] = "ACADEMIC"
        test["sourceFolder"] = "Bo Cambridge IELTS 13_ Ha English.pdf"
        test["savedAt"] = now_iso

        for p_idx, part in enumerate(test.get("parts", [])):
            part["order"] = p_idx
            if "audioUrl" in part:
                audio_url = part.pop("audioUrl")
                if "meta" not in part or not isinstance(part["meta"], dict):
                    part["meta"] = {}
                part["meta"]["audioUrl"] = audio_url

            for q in part.get("questions", []):
                q["order"] = q["number"] - 1

        if test["skill"] == "LISTENING":
            test["audioFiles"] = [
                p["meta"]["audioUrl"]
                for p in test.get("parts", [])
                if isinstance(p.get("meta"), dict) and p["meta"].get("audioUrl")
            ]

        slug = test["slug"]
        out_path = os.path.join("data", "tests", f"{slug}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(test, f, indent=2, ensure_ascii=False)

        total_q = sum(len(p["questions"]) for p in test["parts"])
        print(f"Generated {out_path} ({test['skill']}): {len(test['parts'])} parts, {total_q} questions")


if __name__ == "__main__":
    build_all()
