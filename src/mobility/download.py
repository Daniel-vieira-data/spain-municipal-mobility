"""Download the daily trip files: uv run python -m mobility.download 2024-10-01"""

import argparse
from datetime import date
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = (
    "https://movilidad-opendata.mitma.es/estudios_basicos/por-municipios/viajes/ficheros-diarios"
)
RAW_DIR = Path("data/raw")


def file_url(day: date) -> str:
    return f"{BASE_URL}/{day:%Y-%m}/{day:%Y%m%d}_Viajes_municipios.csv.gz"


def new_session() -> requests.Session:
    retry = Retry(total=4, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def download_day(day: date, raw_dir: Path, session: requests.Session) -> Path:
    """Save one day, unless it is already there. A cut download never looks like a finished one."""
    target = raw_dir / file_url(day).rsplit("/", 1)[1]
    if target.exists():
        return target
    raw_dir.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(target.name + ".part")
    with session.get(file_url(day), stream=True, timeout=60) as response:
        response.raise_for_status()
        expected = int(response.headers["Content-Length"])
        with partial.open("wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                file.write(chunk)
    received = partial.stat().st_size
    if received != expected:
        raise OSError(f"{target.name}: expected {expected} bytes, received {received}")
    partial.replace(target)
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("days", nargs="+", type=date.fromisoformat, metavar="YYYY-MM-DD")
    parser.add_argument("--raw-dir", type=Path, default=RAW_DIR)
    args = parser.parse_args()
    session = new_session()
    for day in args.days:
        print(download_day(day, args.raw_dir, session))


if __name__ == "__main__":
    main()
