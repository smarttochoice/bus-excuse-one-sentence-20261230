import os

SENTENCE = (
    "I saw you waving, but nobody onboard pulled my cord and this is a "
    "request stop, so legally you were just doing enthusiastic jazz hands "
    "at a passing bus."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
