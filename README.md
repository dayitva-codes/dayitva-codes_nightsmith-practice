# nightsmith-practice

Seeded Python target repository for **Nightsmith v1**.

- 15 Python modules (`app/`, `config/`) with high pytest line coverage (>90%) so SonarQube's 80% `new_coverage` quality gate passes cleanly.
- 32 safe allowlisted issues (`python:S1481`, `python:S1128`, `python:S1854`) across 12 modules.
- 3 unsafe/forbidden issues (`python:S3776` high cognitive complexity in `app/legacy_engine.py`, plus issues in `config/settings.py` and `tests/test_calc.py`) to verify Nightsmith skips them into **Needs a human**.
