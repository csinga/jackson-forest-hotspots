# Where forest loss clusters

Jackson County, Oregon · 2000 to 2024

Forest disturbance in southern Oregon forms clusters that cross roads and administrative boundaries.

I used the Hansen Global Forest Change data with roads, water bodies and place names to put three levels of loss intensity in context. The high-loss class helps prioritize a closer review of the satellite record. Fire, harvest and other disturbances can produce similar signals, so a hotspot alone cannot establish the cause.

[![Forest loss intensity across Jackson County, from low in yellow to high in red](https://csinga.github.io/previews/jackson.jpg)](https://csinga.github.io/media/jackson.png)

[Portfolio study](https://csinga.github.io/projects/jackson/) · [Plate 1](https://csinga.github.io/media/jackson.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The northwest corner has three loss pixels out of four observed cells. The output separates the high-intensity zone from actual loss.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python neighborhood.py
python neighborhood.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](neighborhood.py) · [Tests](test_neighborhood.py)

## How it works

Enter a binary grid of original forest cells, using 1 for loss, 0 for retained forest and null for unsurveyed or nonforest land. A square moving window computes loss divided by observed forest pixels. The radius is in cells and the two class breaks are inclusive lower bounds. Cells below the minimum support are masked.

## Interpretation and limits

The cuts illustrate descriptive intensity classes. They do not imply statistical significance. Values near a boundary rely on smaller windows. Use equal-area cells and validate any proposed priority site against local imagery.

Author · Cedric Singa
