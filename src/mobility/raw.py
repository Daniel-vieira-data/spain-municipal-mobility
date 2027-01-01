"""Read the raw files with Spark and count their rows: uv run python -m mobility.raw"""

import argparse
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import StringType, StructField, StructType

from mobility.download import RAW_DIR

# Everything is read as text: codes such as 01001 would lose the leading zero as numbers.
COLUMNS = [
    "fecha",
    "periodo",
    "origen",
    "destino",
    "distancia",
    "actividad_origen",
    "actividad_destino",
    "estudio_origen_posible",
    "estudio_destino_posible",
    "residencia",
    "renta",
    "edad",
    "sexo",
    "viajes",
    "viajes_km",
]
SCHEMA = StructType([StructField(name, StringType()) for name in COLUMNS])


def new_spark() -> SparkSession:
    return (
        SparkSession.builder.appName("spain-municipal-mobility")
        .master("local[*]")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )


def read_raw(spark: SparkSession, path: Path) -> DataFrame:
    """Read only the trip files. Spark fails if a header is not the expected one."""
    return spark.read.csv(
        str(path),
        schema=SCHEMA,
        sep="|",
        header=True,
        enforceSchema=False,
        pathGlobFilter="*_Viajes_municipios.csv.gz",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=RAW_DIR)
    args = parser.parse_args()
    spark = new_spark()
    try:
        per_day = read_raw(spark, args.raw_dir).groupBy("fecha").count().orderBy("fecha")
        for row in per_day.collect():
            print(f"{row['fecha']}: {row['count']:,} rows")
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
