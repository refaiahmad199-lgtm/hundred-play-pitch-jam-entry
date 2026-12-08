import os

# Twist: the enemy is not scripted AI but the player's own delayed movement,
# so replayability comes from reshuffled clone timing, hazards and footprints.
ENTRY = (
    "Name: Three Seconds Ago\n"
    "Hook: Your hunter is you from three seconds ago, copying every step, so every escape route becomes a trap you built for yourself.\n"
    "Core loop: In the first 30 seconds, sprint around a tiny arena grabbing stars, bait your echo across spikes and lasers, then dodge the exact path you just ran.\n"
    "Why replay: Each run reshuffles clone delay, speed and count, arena hazards, and footprint powers like ice, magnets and bombs, forcing completely new routes every time."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
