"""Write a three-word production outage alert with a parenthetical reason."""

import os

# Draft candidates considered:
# - "Deploy Ate Prod (tests passed locally)" — familiar, a little flat.
# - "Pager Brought Friends (they all brought pagers)" — recursive, but generic.
# - "Friday Deploy Survived (production did not)" — sharp, but Friday-deploy is a cliche.
# The rollback escalation is more specific to production and lands in one read.
# Revision: "had offspring" is shorter and stranger than "reproduced", and a
# smaller text also wins the exact-tie break in the rules.
ENTRY = "Rollback Needs Rollback (deploy had offspring)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
