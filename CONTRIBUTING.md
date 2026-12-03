# Contributing

1. Open an issue describing the bug, expected behavior, operating system, and Python version.
2. Keep changes focused and include a regression test where practical.
3. Do not commit credentials, certificates, browser profiles, logs, memory files, generated projects, or personal data.
4. Prefer typed interfaces, small modules, explicit errors, and standard-library solutions where practical.
5. Run `python -m compileall -q .` and `python -m unittest discover -s tests -v` before submitting.
6. Document platform-specific behavior and optional dependencies.
7. Never add a license, remove attribution, or relicense third-party code without the relevant rights holder's approval.

Pull requests should explain the problem, the implementation, security implications, and the tests actually run. Do not claim manual testing that was not performed.
