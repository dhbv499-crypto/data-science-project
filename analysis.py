"""Birthday matches under a uniform, independent 365-day model."""
from collections import Counter
from pathlib import Path
from random import Random
from math import prod

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
INK, TEAL, GOLD = "#18343b", "#007c79", "#ad550c"


def any_match(n):
    return 1 - prod((365 - i) / 365 for i in range(n))


def fixed_match(n):
    return 1 - (364 / 365) ** (n - 1)


def label(x, y, message, anchor="start", size=17):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}">{message}</text>'


def line(x1, y1, x2, y2, color="#cddbd7"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}"/>'


def save(name, title, elements):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 440" role="img">'
           f'<title>{title}</title><rect width="820" height="440" fill="#f7faf7"/>'
           f'<g font-family="Arial, sans-serif" fill="{INK}">')
    (OUT / name).write_text(svg + "".join(elements) + "</g></svg>", encoding="utf-8")


def draw_curves():
    x = lambda n: 80 + (n - 2) * 700 / 58
    y = lambda p: 350 - 245 * p
    items = [label(35, 44, "Who shares a birthday?", size=29),
             label(35, 77, "Chance of a shared birthday as the class grows")]
    for tick in range(0, 101, 25):
        h = y(tick / 100)
        items.extend([line(80, h, 780, h), label(70, h+5, f"{tick}%", "end")])
    for n in [2, 10, 20, 30, 40, 50, 60]:
        items.append(label(x(n), 380, n, "middle"))
    for probability, color in [(any_match, TEAL), (fixed_match, GOLD)]:
        points = " ".join(f"{x(n):.2f},{y(probability(n)):.2f}" for n in range(2, 61))
        items.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="4"/>')
    a = x(23)
    for probability, color, caption in [
        (any_match, TEAL, "Any two students share a birthday"),
        (fixed_match, GOLD, "Someone shares your birthday"),
    ]:
        value = probability(23)
        b = y(value)
        items.append(f'<circle cx="{a}" cy="{b}" r="6" fill="{color}"/>')
        items.append(line(a+5, b+2, a+22, b+7, color))
        items.append(label(a+27, b+13, f"{caption} ({value:.2%})"))
    items.extend([label(a, 398, "23", "middle", 15), label(430, 426, "Class size", "middle")])
    save("probabilities.svg", "Birthday match probabilities by class size", items)


def draw_histogram(counts):
    bins = Counter(c // 5 * 5 for c in counts)
    low, high = min(bins), max(bins)
    starts = list(range(low, high+1, 5))
    width = 710 / len(starts)
    peak = ((max(bins.values()) + 9) // 10) * 10
    items = [label(35, 44, "How many of 100 classes have a birthday match?", size=27),
             label(35, 78, "200 independent batches of 100 classes with 23 students each. Vertical axis: batches.")]
    for tick in range(0, peak+1, 10):
        h = 348 - 225*tick/peak
        items.extend([line(65, h, 775, h), label(55, h+5, tick, "end")])
    for i, start in enumerate(starts):
        left = 65 + i*width
        height = 225*bins[start]/peak
        items.append(f'<rect x="{left+3}" y="{348-height}" width="{width-6}" height="{height}" fill="{TEAL}"/>')
        items.append(label(left+width/2, 377, f"{start}–{start+4}", "middle", 15))
    items.append(label(420, 419, "Classes with at least one match per 100 classes", "middle"))
    save("sampling.svg", "Distribution of birthday matches across batches", items)


def main():
    rng = Random(7204)
    counts = []
    for _ in range(200):
        matches = sum(len({rng.randrange(365) for _ in range(23)}) < 23 for _ in range(100))
        counts.append(matches)
    data = "batch,matching_classes,total_classes\n" + "".join(
        f"{i},{count},100\n" for i, count in enumerate(counts, 1))
    (ROOT / "batches.csv").write_text(data, encoding="utf-8")
    draw_curves()
    draw_histogram(counts)
    print(f"22: {any_match(22):.2%}; 23: {any_match(23):.2%}; fixed: {fixed_match(23):.2%}")
    print(f"Simulated: {sum(counts)}/20000; range: {min(counts)} to {max(counts)}")


if __name__ == "__main__":
    main()
