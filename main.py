import os

# One-line SOL call for tomorrow (Dec 11): $58.75.
# Basis at write time (Dec 10, ~21:40 CST): SOL ~$59.70, down ~4% in 24h,
# 24h range $59.50-$63.25; twice failed above $62 (Dec 9 high $63.27,
# Dec 10 high ~$62.40); $58.50 support tested Dec 7 ($58.94), Dec 8 ($58.58)
# and Dec 9 ($58.88). Expect sellers to press it a third time tomorrow,
# with dip buyers stepping in only near the week's lows.
CALL = "SOL hits $58.75 on Dec 11 as sellers test the $58.50 support a third time after two failed breaks above $62, and buyers only step in at the week's lows."

# Gate: entry.txt must be 1-160 characters, so the call itself stays under 160.
assert 1 <= len(CALL) <= 159, f"call length {len(CALL)}"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
