"""
pydigidoc - Python bindings for libdigidocpp

Create, validate and handle digitally signed documents (ASiC-E, BDOC, etc).
"""

from __future__ import annotations

import os as _os

from pydigidoc.digidoc import (
    # Module-level functions (already snake_case or lowercase)
    terminate,
    version,
    app_info,
    user_agent,
    initialize_lib as _initialize_lib_raw,
    # Container
    Container,
    ContainerOpenCB,
    # Data types
    DataFile,
    Signature,
    # Signers
    Signer,
    PKCS11Signer,
    PKCS12Signer,
    ExternalSigner,
    # Configuration
    Conf,
    ConfV2,
    ConfV3,
    ConfV4,
    ConfV5,
    XmlConf,
    DigiDocConf,
    # Container types (template instantiations)
    StringVector,
    StringMap,
    DataFiles,
    Signatures,
    TSAInfos,
    # Structs
    TSAInfo,
)

__version__ = "0.0.4"

# Path to bundled schema/config files
_SCHEMA_DIR = _os.path.join(_os.path.dirname(__file__), "schema")

# SK's test TSL (https://github.com/open-eid/test-TL) and the certificate that signs it (valid until 2028-11-12)
TEST_TSL_URL = "https://open-eid.github.io/test-TL/tl-mp-test-EE.xml"
_TEST_TSL_CERT = _os.path.join(_os.path.dirname(__file__), "trusted-test-tsl.crt")


def _use_test_tsl() -> None:
    import ssl

    # libdigidocpp follows a LOTL pointer only when <territory>.xml already exists in the TSL cache, and creates
    # that placeholder itself only for 2-letter territories. The test list's territory is EE_T, so seed it.
    open(_os.path.join(_SCHEMA_DIR, "EE_T.xml"), "a").close()

    conf = DigiDocConf(_SCHEMA_DIR)
    conf.set_tslurl(TEST_TSL_URL)
    with open(_TEST_TSL_CERT) as f:
        conf.add_tslcert(ssl.PEM_cert_to_DER_cert(f.read()))
    conf.thisown = 0  # libdigidocpp owns the configuration after Conf.init()
    # initialize_lib() keeps an existing configuration instead of creating its own
    Conf.init(conf)


def initialize(app_name: str = "libdigidocpp", user_agent: str = "", test_tsl: bool = False) -> None:
    """Initialize the libdigidocpp library with bundled schema files.

    Uses the schema files bundled in the wheel so no system-wide
    installation of libdigidocpp is required.

    With ``test_tsl=True``, signatures are validated against SK's test TSL instead of
    the EU LOTL, so certificates from SK's DEMO/TEST services (Smart-ID and Mobile-ID
    demo, test ID-cards, demo OCSP) validate. Never enable it in production.
    """
    if test_tsl:
        _use_test_tsl()
    if user_agent:
        _initialize_lib_raw(app_name, user_agent, _SCHEMA_DIR)
    else:
        _initialize_lib_raw(app_name, _SCHEMA_DIR)


def initialize_lib(app_name: str, path: str, user_agent: str = "") -> None:
    """Initialize with a custom schema/config directory."""
    if user_agent:
        _initialize_lib_raw(app_name, user_agent, path)
    else:
        _initialize_lib_raw(app_name, path)


__all__ = [
    "__version__",
    "TEST_TSL_URL",
    # Functions
    "initialize",
    "terminate",
    "version",
    "app_info",
    "user_agent",
    "initialize_lib",
    # Container
    "Container",
    "ContainerOpenCB",
    # Data types
    "DataFile",
    "Signature",
    # Signers
    "Signer",
    "PKCS11Signer",
    "PKCS12Signer",
    "ExternalSigner",
    # Configuration
    "Conf",
    "ConfV2",
    "ConfV3",
    "ConfV4",
    "ConfV5",
    "XmlConf",
    "DigiDocConf",
    # Container types
    "StringVector",
    "StringMap",
    "DataFiles",
    "Signatures",
    "TSAInfos",
    # Structs
    "TSAInfo",
]
