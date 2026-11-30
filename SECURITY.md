# Security Policy

## Supported Versions

| Version | Supported | Python Compatibility |
| :--- | :--- | :--- |
| `1.4.x` | Yes | CPython `3.9` – `3.15+` |
| `< 1.4.0` | No | Upgrade to `1.4.0+` |

## Execution & Threat Model

- **Zero Third-Party Dependencies**: `cosmic_pattern`, `demonstrators`, `benchmarks`, and `methodologies` rely exclusively on the Python standard library, eliminating transitive third-party package dependencies.
- **Deterministic Local Computation**: Library functions perform pure mathematical, array, graph, and bit-level computations in memory without network sockets, shell interpolation, `eval`/`exec` on untrusted strings, or `pickle` deserialization.
- **Unicode Identifier Sanitization**: [`demonstrators/unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py) provides deterministic detection of visual Greek/Latin/Mathematical-Alphanumeric homographs (`P` vs. `Π`, invisible `U+2061..U+2064` operators) in source identifiers.

## Reporting a Vulnerability

If you discover a security issue (such as an algorithmic complexity DoS, parser edge case, or CI workflow misconfiguration):

1. Please use **GitHub Private Vulnerability Reporting** on [`https://github.com/TheCosmicPattern/dossiers/security/advisories/new`](https://github.com/TheCosmicPattern/dossiers/security/advisories/new) rather than opening a public issue if the bug affects downstream consumers.
2. Include a minimal standard-library Python reproduction script and your Python version (`python3 --version`).
3. Reports are acknowledged within 72 hours, and verified fixes are released with regression tests in `tests/`.
