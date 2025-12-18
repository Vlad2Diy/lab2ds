import importlib

def test_pandas_installed():
    assert importlib.util.find_spec("pandas") is not None
