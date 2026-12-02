# ADR-0010: Testing Rules

- **Status:** Proposed
- **Date:** 2026-12-02

## Context

Consistent testing rules are needed to ensure that tests are reliable, understandable, and maintainable.

## Decision

The MeshWatch team agrees on the following testing rules:

1. All tests must follow the Arrange, Act, Assert (AAA) structure.
2. Each test should verify only one condition.
3. Tests must not use real third-party services.
4. Developers must run all tests locally before opening a pull request.
5. The pull request description must confirm that the tests were executed.
6. Reviewers must also run the tests before approving a pull request.
