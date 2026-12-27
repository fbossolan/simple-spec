import unittest

from scripts.simple_spec_check import inspect


class SimpleSpecCheckTests(unittest.TestCase):
    def test_valid_tasks_with_evidence(self):
        content = """- [x] T01 — Add model
  - Depends on: none
  - [x] Implement model.
  - [x] Validate model: pytest tests/test_model.py
    Evidence: pytest tests/test_model.py — 2 passed.
- [ ] T02 — Add API
  - Depends on: T01
  - [ ] Implement endpoint.
  - [ ] Validate endpoint: pytest tests/test_api.py
"""
        self.assertEqual(inspect(content), [])

    def test_duplicate_ids_are_reported(self):
        content = """- [ ] T01 — First
  - [ ] Implement first.
  - [ ] Validate first.
- [ ] T01 — Duplicate
  - [ ] Implement second.
  - [ ] Validate second.
"""
        self.assertTrue(any("duplicate task ID T01" in error for error in inspect(content)))

    def test_missing_dependency_is_reported(self):
        content = """- [ ] T01 — First
  - Depends on: T99
  - [ ] Implement first.
  - [ ] Validate first.
"""
        self.assertTrue(any("dependency T99 does not exist" in error for error in inspect(content)))

    def test_cycle_is_reported(self):
        content = """- [ ] T01 — First
  - Depends on: T02
  - [ ] Implement first.
  - [ ] Validate first.
- [ ] T02 — Second
  - Depends on: T01
  - [ ] Implement second.
  - [ ] Validate second.
"""
        self.assertTrue(any("dependency cycle" in error for error in inspect(content)))

    def test_checked_validation_requires_evidence(self):
        content = """- [x] T01 — First
  - [x] Implement first.
  - [x] Validate first.
"""
        self.assertTrue(any("has no inline or following-line Evidence" in error for error in inspect(content)))


if __name__ == "__main__":
    unittest.main()
