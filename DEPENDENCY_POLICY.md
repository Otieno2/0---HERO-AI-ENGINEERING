# Dependency and runtime policy

The examples are designed for Python 3.11+. The assembly environment used Python 3.13.5. That is a syntax/runtime observation, not a compatibility guarantee for every optional dependency or operating system.

- Core projects prefer the Python standard library.
- Optional packages are listed per project and in the root `pyproject.toml` extras.
- A production publisher should run a clean install on each supported operating system, generate platform-specific lock files, and record exact versions and hashes before sale.
- Avoid copying a transient global environment into a lock file: resolve dependencies from a clean environment for the target platform.
- Model identifiers, model weights, tokenizer files and GPU runtimes are separate deliverables and are not bundled here.
