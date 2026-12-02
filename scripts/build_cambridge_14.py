"""Generate all 16 JSON files for Cambridge IELTS 14 (test-47 through test-50, all 4 skills)."""
from __future__ import annotations

from c14_c15_helpers import write_test_json
import cambridge_14_t1
import cambridge_14_t2
import cambridge_14_t3
import cambridge_14_t4


def main() -> None:
    builders = [
        cambridge_14_t1,
        cambridge_14_t2,
        cambridge_14_t3,
        cambridge_14_t4,
    ]
    written = []
    for mod in builders:
        for payload in mod.build_all():
            path = write_test_json(payload)
            written.append(path.name)
    print(f"Generated {len(written)} Cambridge 14 files:")
    for name in written:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
