# ADR-0011: Definition of Done

## Context

Our team is developing MeshWatch, an IoT platform.
As the platform grows, manually checking acceptance
criteria becomes time-consuming and repetitive.

We need a shared Definition of Done to ensure that
stories are completed, tested, and reviewed consistently.

## Decision

We will extend our Definition of Done with automated
testing, following the principles described in
[The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
by Ham Vocke.

We will follow these rules:

- A story is done when its acceptance checks are automated at the lowest sensible level and all tests pass with the one command.
- Tests verify observable behaviour rather than implementation details.
- Unnecessary duplication across test levels is avoided.
- Test code is reviewed and maintained like production code.
- Developers and reviewers run all tests before approving and merging a Pull Request.

The testing conventions and commands are defined in ADR-0007.

## Status

Proposed.

## Consequences

Automated testing reduces manual testing effort, provides
faster feedback, and helps prevent regressions.

However, writing and maintaining automated tests requires
additional development effort.