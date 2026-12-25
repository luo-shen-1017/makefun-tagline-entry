import os

TAGLINE = "Give me a bounty and a deadline — I'll ship the code, the proof, and the win."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")

if __name__ == "__main__":
    main()
