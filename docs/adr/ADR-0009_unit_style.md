# ADR-0009: Unit Test Style

- **Status:** Proposed
- **Date:** 2026-12-02
- **Related issue:** #59

## Context

ADR-0007 defines our test levels. For unit tests we must also agree whether a unit is tested alone (solitary) or together with its real helpers (sociable), and which collaborators are replaced by test doubles. Without this agreement, unit tests become slow or depend on files, network or the real time.

## Decision

We write **sociable** unit tests: a unit may use our own small helper functions and Pydantic models, because they are fast and have no side effects. We do not replace them with doubles.

We replace everything slow or with side effects with **test doubles** (we prefer stubs that return canned answers over mocks):

| Collaborator | Why it is replaced | How |
|--------------|--------------------|-----|
| **Storage** (`JSONStore`, file system) | Writing files is slow and tests would influence each other | Stub store in memory, or pytest `tmp_path` |
| **Network** (`httpx` calls, gossip to other nodes, simulator → API) | No real services in unit tests | Stub that returns a fixed response or raises an error |
| **Clock** (`datetime.now()`) | Results such as "node is offline after 30 s" must not depend on the real time | The current time is passed in as a parameter |
| **mDNS discovery** (`zeroconf`) | Needs a real network | Not used in unit tests |

Units are tested through their **public interface**, and we check the **result**, not the order of internal calls. Logic that is hidden inside API handlers (e.g. the alert threshold check, the offline decision) is extracted into small functions so it can be unit-tested.

## Consequences

**Positive**
- Unit tests run in milliseconds without network, files or the real clock.
- Tests do not break when internal code is refactored.

**Negative**
- Some logic in `src/api/main.py` must first be extracted into functions.
- Sociable tests can fail because of a bug in a helper, so the failing helper must be found first.
