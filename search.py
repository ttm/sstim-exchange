"""Synthetic concept lookups. Only the versioned public catalogue is fetched."""
import argparse
import sstim

QUERIES = [
    ("haptics", "haptic"),
    ("vibration motor", "vibration"),
    ("skin vibration", "vibrotactile"),
    ("visual flicker frequency", "flicker"),
    ("guided breathing", "breath"),
    ("SSVEP targets", "steady-state"),
    ("SSVEP", "steady-state"),
    ("phase offset", "phase offset"),
    ("initial phase", "initial phase"),
    ("binaural beats", "binaural beats"),
    ("carrier frequency", "carrier frequency"),
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    for original, related in QUERIES:
        hits = sstim.search(original, release="0.22.0", offline=args.offline, limit=3)
        if hits:
            print(original, "→", hits[0].curie)
        else:
            more = sstim.search(related, release="0.22.0", offline=args.offline, limit=3)
            print(original, "→ no literal hits. Review", related, [h.curie for h in more])
