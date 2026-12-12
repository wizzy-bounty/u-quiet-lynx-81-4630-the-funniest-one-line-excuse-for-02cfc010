import os

ENTRY = (
    "Sorry I'm late \u2014 my toddler hid my keys in the dog's water bowl, "
    "then demanded a standing ovation for the magic trick."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
