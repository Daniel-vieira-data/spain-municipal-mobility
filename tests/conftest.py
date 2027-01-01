import pytest

from mobility.raw import new_spark


@pytest.fixture(scope="session")
def spark():
    session = new_spark()
    yield session
    session.stop()
