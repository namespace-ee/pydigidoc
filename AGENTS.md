# pydigidoc

Python bindings for [libdigidocpp](https://github.com/open-eid/libdigidocpp) via SWIG. Produces installable wheels for creating, validating, and handling digitally signed documents (ASiC-E, BDOC, etc).

## Architecture

- `libdigidocpp/` — upstream C++ library as a git submodule (pinned to v4.5.2)
- `CMakeLists.txt` — builds upstream statically, then builds SWIG Python module
- `swig/pydigidoc.i` — thin wrapper: `%rename` for snake_case + `%include "libdigidocpp.i"`
- `src/pydigidoc/__init__.py` — re-exports SWIG symbols, wraps `initialize()` to use bundled schema files
- Schema files are bundled in the wheel under `pydigidoc/schema/`

## Key decisions

- **Static linking** (`BUILD_SHARED_LIBS=OFF`) — self-contained wheels, LGPL-2.1 compliance via RELINKING.md + sdist source
- **`install()` override** — suppresses all upstream install rules. Originally for the Windows `$<TARGET_PDB_FILE:...>` failure, fixed upstream in [#722](https://github.com/open-eid/libdigidocpp/pull/722) (v4.5.0+); kept because it also keeps upstream headers and static libraries out of the wheel.
- **`digidocpp_EXPORTS` hack** — defines `digidocpp_EXPORTS` on static targets so `Exports.h` doesn't default to `__declspec(dllimport)` on Windows. [#723](https://github.com/open-eid/libdigidocpp/pull/723) is merged upstream but not in v4.5.2; remove after the next upstream release includes it.
- **SWIG `%rename` before `%include`** — order matters, upstream `.i` declares `%module(directors="1") digidoc`

## Test

```bash
uv sync --dev
uv run pytest tests/ -v
```

## Build

```bash
# System deps (Ubuntu): libssl-dev libxml2-dev zlib1g-dev libxmlsec1-dev
uv build --wheel
```

Uses scikit-build-core as the build backend bridging CMake. Requires C++23, SWIG 4.0+, CMake 3.20+.

## Git

Never use `git -C <path>` — always run git commands from the working directory.

## CI

`.github/workflows/build.yml` — 4 jobs:
1. `build` — every push, Ubuntu only
2. `build_wheels` — on release, cibuildwheel v3.3.1 across Linux/macOS/Windows
3. `build_sdist` — on release
4. `publish` — OIDC trusted publishing to PyPI

Linux wheels build OpenSSL and xmlsec1 from source inside manylinux_2_28 with GCC 13.

## Version management

`bump-my-version` configured in pyproject.toml. Updates version in pyproject.toml, `__init__.py`, and CMakeLists.txt, commits, and tags.
