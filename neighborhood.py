"""Where forest loss clusters."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


def analyze(data):
    radius, minimum = data["radius"], data["minimum"]
    lo, hi = data["thresholds"]
    if not isinstance(radius,int) or radius < 0 or not 0 <= lo < hi <= 1 or minimum < 1:
        raise ValueError("Invalid window or thresholds")
    pixels = {(r,c):v for r,c,(v,) in cells(data,"loss") if v is not None}
    if not set(pixels.values()) <= {0,1}:
        raise ValueError("Forest loss must be binary")
    unit = hectares(data)
    table = []
    for (r,c), value in pixels.items():
        window = [pixels[i,j] for i in range(r-radius,r+radius+1)
                  for j in range(c-radius,c+radius+1) if (i,j) in pixels]
        ratio = sum(window) / len(window)
        zone = "high" if ratio >= hi else "moderate" if ratio >= lo else "low"
        table.append(dict(row=r, col=c, support=len(window), rate=round(ratio,5),
                          zone=zone if len(window)>=minimum else None))
    return dict(high_zone_ha=sum(x["zone"]=="high" for x in table)*unit,
                actual_loss_ha=sum(pixels.values())*unit, cells=table)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
