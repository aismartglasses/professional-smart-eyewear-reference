# Contributing

Issues and pull requests are welcome. Use a minimal reproducible synthetic fixture, specify Python version and operating system, and explain expected versus actual results. Document units, assumptions, edge cases, and data provenance. Do not submit confidential or third-party material without the necessary rights.

1. Fork and branch from the current default branch.
2. Run `cd toolkit && python -m unittest discover -s tests -v`.
3. Add regression tests, update assumptions, and update examples when behavior changes.
4. Open a PR with rationale, test results and limitations. Do not claim hardware validation from synthetic tests.
5. Maintainer review and passing CI are the intended merge gate, not an assertion that branch protection is configured.

By contributing to the Apache-2.0 toolkit, you agree to license your contribution under Apache-2.0 and represent that you have the rights to do so. Historical publications are outside this contribution scope.

Be constructive and respectful. Maintainer: @aismartglasses. Security concerns follow [SECURITY](SECURITY.md).
