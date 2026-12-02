"""Generate all 16 JSON files for Cambridge IELTS 15 (test-51 through test-54, all 4 skills)."""
from __future__ import annotations

from c14_c15_helpers import write_test_json
import cambridge_15_t1
import cambridge_15_t2
import cambridge_15_t3
import cambridge_15_t4


def main() -> None:
    builders = [
        cambridge_15_t1,
        cambridge_15_t2,
        cambridge_15_t3,
        cambridge_15_t4,
    ]
    written = []
    for mod in builders:
        for payload in mod.build_all():
            path = write_test_json(payload)
            written.append(path.name)
    print(f"Generated {len(written)} Cambridge 15 files:")
    for name in written:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
