from os import environ
from pathlib import Path

ENTRY = 'In 2027, central banks will quietly hoard physical gold bars while telling retail investors to buy AI-managed Bitcoin ETFs.'


def deliver() -> str:
    text = " ".join(ENTRY.strip().split())
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    print(deliver())
