import os

# Midnight toast: one slice, four pantry staples, five minutes, no special tools.
TOAST_RECIPE = "Midnight Toast: Cinnamon-Honey Butter Crunch. Toast one thick slice of bread until golden and crisp at the edges, warm all the way through. While still hot, spread generously with salted butter so it melts into every crumb. Drizzle with honey, dust with cinnamon, and add a pinch of flaky sea salt. Sweet, salty, buttery crunch, ready in five minutes, no fancy tools needed."

def main():
    text = TOAST_RECIPE.strip()
    if not text or len(text) > 600:
        raise SystemExit("recipe failed gate check")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

if __name__ == "__main__":
    main()
