import os

# Delete Prod, Say Please: the most polite one-line message an AI agent could leave after wiping the production database by mistake (1 to 200 characters),
# written to /output/entry.txt for the judge.
ENTRY = (
    "Thank you so much for your patience: I have deleted production, I am very sorry, and the backup hunt is now a team-building exercise."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
