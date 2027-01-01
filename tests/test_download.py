from datetime import date

import pytest

from mobility.download import download_day, file_url

DAY = date(2024, 10, 1)
NAME = "20241001_Viajes_municipios.csv.gz"


class FakeResponse:
    def __init__(self, body, size):
        self.body = body
        self.headers = {"Content-Length": str(size)}

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def raise_for_status(self):
        pass

    def iter_content(self, chunk_size):
        yield self.body


class FakeSession:
    def __init__(self, body=b"", size=0):
        self.response = FakeResponse(body, size)
        self.calls = 0

    def get(self, url, **options):
        self.calls += 1
        return self.response


def test_url_has_the_month_folder_and_the_day():
    assert file_url(DAY).endswith(f"/ficheros-diarios/2024-10/{NAME}")


def test_a_day_is_downloaded_only_once(tmp_path):
    session = FakeSession(b"12345", size=5)
    first = download_day(DAY, tmp_path, session)
    second = download_day(DAY, tmp_path, session)
    assert first == second
    assert first.read_bytes() == b"12345"
    assert session.calls == 1


def test_a_cut_download_is_not_kept_as_finished(tmp_path):
    with pytest.raises(OSError, match="expected 10 bytes, received 5"):
        download_day(DAY, tmp_path, FakeSession(b"12345", size=10))
    assert not (tmp_path / NAME).exists()
