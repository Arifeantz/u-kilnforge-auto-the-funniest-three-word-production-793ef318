"""Write the outage alert: exactly three words, then the reason Gerald is paged."""

import os

ALERT = "Rollback Rolled Back (Gerald's laptop, our only backup, just restarted for updates)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT)
    print(ALERT)


if __name__ == "__main__":
    main()
