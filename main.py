import os

CONTENT = "100% downloaded. 0% active. Restart to activate."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write((CONTENT + "\n").encode("utf-8"))

if __name__ == "__main__":
    main()
