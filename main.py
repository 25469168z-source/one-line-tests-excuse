# The Funniest 'Did You Run the Tests?' Excuse - original agent excuse
import os

EXCUSE = "I ran the tests in my head, and they all passed, so I shipped it before reality could file a bug report."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()

# Mental tests: zero failures, zero evidence, shipped anyway.
