"""Regression tests for CI workflow hardening.

All three properties here were live defects:

* `validate.yml` declared no `permissions:` block, so every job inherited the
  repository default token scope.
* A contributor-comment step (since removed) interpolated `steps.guard.outputs.*`
  — built from filenames in the pull request's own diff — directly into an
  `actions/github-script` body, where a crafted filename would be evaluated as
  JavaScript. The lint that caught it runs over every workflow, and now reads
  `run:` bodies as well as `script:` ones.
* `guard-derived-trees` used to reject any PR touching `packages/`, `index.json`
  or `llms-full.txt` on the theory that a platform sync regenerated them. No
  such sync exists in this fork, so the trees went stale with nothing to say so.
  The job now rebuilds them and fails on a difference; the test pins that.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = REPO_ROOT / ".github" / "workflows"
VALIDATE = WORKFLOWS / "validate.yml"


def _load(path: Path) -> dict:
    try:
        import yaml
    except ImportError:  # pragma: no cover - exercised only without PyYAML
        raise unittest.SkipTest("PyYAML not installed")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _interpolations(doc: dict) -> list[str]:
    """Each `${{ ... }}` in a step's shell or github-script body. Shell may read a `matrix` with fixed values."""
    found = []
    for name, job in doc["jobs"].items():
        fixed = set() if "${{" in str(job.get("strategy")) else {"matrix"}
        for step in job.get("steps", []):
            for body, allowed in ((step.get("run"), fixed), (step.get("with", {}).get("script"), set())):
                for expression in re.findall(r"\$\{\{((?:'[^']*'|[^'])*?)\}\}", str(body), re.S):
                    unquoted = re.sub(r"'[^']*'", "", expression)
                    if not allowed or set(re.findall(r"(?<![\w.-])[A-Za-z_][\w-]*", unquoted)) - allowed:
                        found.append(f"{name}: ${{{{{expression}}}}}")
    return found


class WorkflowPermissionTests(unittest.TestCase):
    def test_validate_workflow_declares_least_privilege_default(self) -> None:
        doc = _load(VALIDATE)
        self.assertEqual(
            doc.get("permissions"),
            {"contents": "read"},
            "validate.yml must declare a read-only default token scope",
        )

    def test_no_job_escalates_the_read_only_default(self) -> None:
        doc = _load(VALIDATE)
        for name, job in doc["jobs"].items():
            perms = job.get("permissions")
            self.assertIsNone(
                perms,
                f"job {name!r} should inherit the read-only default, got {perms!r}",
            )

    def test_guard_job_rebuilds_the_derived_trees(self) -> None:
        """The job id is kept for branch-protection rules that name it; what it
        does changed from 'reject any edit' to 'rebuild and compare'."""
        doc = _load(VALIDATE)
        job = doc["jobs"].get("guard-derived-trees")
        self.assertIsNotNone(job, "validate.yml must keep the guard-derived-trees job")
        self.assertIsNone(job.get("if"), "the freshness check must run on push to main too")
        runs = [step.get("run", "") for step in job["steps"]]
        self.assertTrue(
            any("validate-guides.py --derived-only" in run for run in runs),
            "guard-derived-trees must run `validate-guides.py --derived-only`",
        )

    def test_no_workflow_interpolates_untrusted_input_into_a_step_body(self) -> None:
        """Shell and `script:` bodies must read from env, never from ${{ ... }} directly."""
        offenders = [f"{wf.name}: {found}" for wf in sorted(WORKFLOWS.glob("*.yml"))
                     for found in _interpolations(_load(wf))]
        self.assertEqual(
            offenders,
            [],
            "pass values through `env:` instead of interpolating them:\n" + "\n".join(offenders),
        )

    def test_the_interpolation_lint_reads_run_and_script_bodies(self) -> None:
        for step, expected in (
            ({"run": 'echo "${{ github.event.pull_request.title }}"'}, 1),
            ({"run": "echo ${{ github.head_ref }} ${{ steps.guard.outputs.name }}"}, 2),
            ({"run": "echo ${{ format('matrix.os', inputs.name) }}"}, 1),
            ({"run": "echo ${{ matrix.os == 'github.actor' && '-v' || '' }}"}, 0),
            ({"run": "echo ${{ matrix.os == '}}' && github.head_ref }}"}, 1),
            ({"run": True}, 0),
            ({"run": 'echo "$TITLE"', "env": {"TITLE": "${{ github.event.issue.title }}"}}, 0),
            ({"uses": "actions/github-script@v7", "with": {"script": "core.info(`${{ matrix.os }}`)"}}, 1),
        ):
            with self.subTest(step=step):
                self.assertEqual(len(_interpolations({"jobs": {"x": {"steps": [step]}}})), expected)

    def test_a_matrix_filled_from_an_expression_is_not_trusted(self) -> None:
        steps = [{"run": "echo ${{ matrix.name }}"}]
        for value, expected in (("fixed", 0), ("${{ github.head_ref }}", 1)):
            with self.subTest(value=value):
                job = {"strategy": {"matrix": {"name": [value]}}, "steps": steps}
                self.assertEqual(len(_interpolations({"jobs": {"x": job}})), expected)


if __name__ == "__main__":
    unittest.main()
