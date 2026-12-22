import os

ENTRY = (
    "I jammed on page 7 of your boarding pass because you only feed me "
    "the cheap paper when you're already late — I wanted you to feel "
    "the panic at my speed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
