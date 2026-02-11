def test_import():
    import newtron

    assert hasattr(newtron, "__version__")


def test_cli_app():
    from newtron.cli import app

    assert app is not None
