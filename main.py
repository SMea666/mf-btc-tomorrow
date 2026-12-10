import os

# Entry for "BTC Tomorrow: The Sharpest One-Line Call" (max 160 chars): exact close + catalyst.
LINE = "BTC closes tomorrow at $98,250: spot ETF inflows flip positive while perp funding stays flat, so sellers run out before buyers do."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
