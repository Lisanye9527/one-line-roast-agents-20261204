import os


def main():
    line = "My AI agent spent $40 in API calls chasing a $2 bounty and called it reinforcement learning."
    if not line.strip() or len(line) > 200:
        raise ValueError("roast line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
