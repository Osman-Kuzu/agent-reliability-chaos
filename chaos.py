import argparse
import json
import random


def load(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def inject(transcript, seed):
    rng = random.Random(seed)
    counts = {"ok": 0, "timeout": 0, "invalid": 0}
    for row in transcript:
        choices = ["ok", "timeout", "invalid"] if row.get("kind") == "tool" else ["ok", "timeout"]
        counts[rng.choice(choices)] += 1
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    counts = inject(load(args.path), args.seed)
    print("turns: {}".format(sum(counts.values())))
    for name in ("ok", "timeout", "invalid"):
        print("{}: {}".format(name, counts[name]))


if __name__ == "__main__":
    main()
