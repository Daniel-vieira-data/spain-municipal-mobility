# Spain Municipal Mobility

[![CI](https://github.com/Daniel-vieira-data/spain-municipal-mobility/actions/workflows/ci.yml/badge.svg)](https://github.com/Daniel-vieira-data/spain-municipal-mobility/actions/workflows/ci.yml)

**How many people travel from Toledo to Madrid to work or study, and at what time?** A PySpark pipeline over the daily trips between Spanish municipalities published by the Ministry of Transport.

> **Work in progress (4–8 January 2027).** So far it downloads the files and reads them with Spark. The plan is in [docs/ROADMAP.md](docs/ROADMAP.md).

## Why Spark

One day, 1 October 2024, has 14,280,149 rows: 157 MB compressed and 1.25 GB as text. The project will use a full week, about 100 million rows if the other days are similar.

## How to run it

You need Linux (on Windows, [WSL](https://learn.microsoft.com/en-us/windows/wsl/install)), [uv](https://docs.astral.sh/uv/) and Java 17. Directly on Windows, Spark cannot read local folders without extra Hadoop binaries.

```bash
uv sync
uv run pytest
uv run python -m mobility.raw --raw-dir sample
```

That reads a [small sample of real rows](sample/README.md). For the full day:

```bash
uv run python -m mobility.download 2024-10-01
uv run python -m mobility.raw
```

The download is 157 MB a day. A day that is already in `data/raw` is not downloaded again, and a cut download is never kept as a finished file. The ministry's server answers 403 to GitHub's machines, so CI uses the sample and full days run on a personal computer.

## About the data

- The ministry estimates trips from anonymised mobile phone records. They are estimates, not a count of people: that is why a row can say 4.236 trips.
- Each row is a group of trips with the same hour, origin, destination, distance band, activities and traveller profile.
- The method changed on 1 July 2025, so figures before and after that date are not directly comparable.

## Source

Basado en datos abiertos MITMA (based on open data from the Spanish Ministry of Transport): [movilidad-opendata.mitma.es](https://movilidad-opendata.mitma.es/). The ministry does not sponsor or endorse this project.
