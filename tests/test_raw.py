import gzip

import pytest

from mobility.raw import COLUMNS, read_raw

# Invented rows, with the same shape as the real files.
ROWS = [
    "20241001|00|01001|01009_AM|10-50|casa|frecuente|no|no|01|10-15|NA|NA|4.236|50.612",
    "20241001|08|45168|28079|50-100|casa|trabajo_estudio|no|no|45|10-15|25-45|mujer|3.5|245.0",
]


def write_file(folder, header):
    path = folder / "20241001_Viajes_municipios.csv.gz"
    path.write_bytes(gzip.compress("\n".join([header, *ROWS]).encode()))
    return path


def test_codes_keep_their_leading_zeros(spark, tmp_path):
    write_file(tmp_path, "|".join(COLUMNS))
    rows = read_raw(spark, tmp_path).orderBy("origen").collect()
    assert [(row["origen"], row["destino"]) for row in rows] == [
        ("01001", "01009_AM"),
        ("45168", "28079"),
    ]


def test_a_changed_header_is_an_error(spark, tmp_path):
    swapped = "|".join(COLUMNS).replace("origen|destino|", "destino|origen|", 1)
    write_file(tmp_path, swapped)
    with pytest.raises(Exception, match="CSV header does not conform to the schema"):
        read_raw(spark, tmp_path).collect()


def test_other_files_in_the_folder_are_ignored(spark, tmp_path):
    path = write_file(tmp_path, "|".join(COLUMNS))
    (tmp_path / "README.md").write_text("# Sample\n")
    path.with_name("20241002_Viajes_municipios.csv.gz.part").write_bytes(b"half a file")
    # collect() and not count(): count() does not check the headers.
    assert len(read_raw(spark, tmp_path).collect()) == len(ROWS)
