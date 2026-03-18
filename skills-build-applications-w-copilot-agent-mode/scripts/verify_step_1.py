import os
import sys


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def main() -> None:
    required_paths = [
        "backend",
        "frontend",
        "docs",
        os.path.join("docs", "STATUS.md"),
    ]

    for path in required_paths:
        if not os.path.exists(path):
            fail(f"Missing required path: {path}")

    with open(os.path.join("docs", "STATUS.md"), "r", encoding="utf-8") as f:
        content = f.read().strip()
        if len(content) < 20:
            fail("docs/STATUS.md exists but looks empty")

    print("PASS: Step 1 structure looks good")


if __name__ == "__main__":
    main()
