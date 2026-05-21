import pytest

import pydigidoc


@pytest.fixture(scope="session")
def lib():
    """Initialize pydigidoc once per test session.

    Session-scoped because libdigidocpp segfaults on re-initialize
    (init -> terminate -> init) on macOS/Windows with current EU TSL
    data. See pydigidoc PR #6 / libdigidocpp upstream.
    """
    pydigidoc.initialize("pydigidoc-test")
    yield
    pydigidoc.terminate()
