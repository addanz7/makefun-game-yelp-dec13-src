import os

ENTRY = "★★☆☆☆ He left me AFK in a swamp through dinner, then came back and looted my corpse like we'd never met."

assert "\n" not in ENTRY
assert len(ENTRY) <= 199

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
