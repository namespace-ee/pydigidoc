import pytest

import pydigidoc


@pytest.fixture(scope="session")
def lib():
    """Initialize pydigidoc once per test session.

    Session-scoped because libdigidocpp crashes on re-initialize
    (init -> terminate -> init) in the same process. Tests that need their
    own initialize() use run_isolated() in test_basic.py.
    """
    pydigidoc.initialize("pydigidoc-test")
    yield
    pydigidoc.terminate()
