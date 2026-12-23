"""Keep inherited Git controls out of temporary fixture repositories."""

import os
import unittest


SAFE_GIT_NAMES = frozenset({
    "GIT_TERMINAL_PROMPT", "GIT_OPTIONAL_LOCKS", "GIT_NO_LAZY_FETCH",
    "GIT_HTTP_LOW_SPEED_LIMIT", "GIT_HTTP_LOW_SPEED_TIME",
    # Restricts parent discovery; cannot redirect explicit fixture-root writes.
    "GIT_CEILING_DIRECTORIES",
})


def _blocked_git_names(environment):
    return sorted(
        name for name, value in environment.items()
        if name.startswith("GIT_") and name not in SAFE_GIT_NAMES
        and not (name == "GIT_PAGER" and value in ("", "cat"))
    )


def require_safe_git_environment(environment=None):
    environment = os.environ if environment is None else environment
    blocked = _blocked_git_names(environment)
    if blocked:
        raise RuntimeError(
            "Unsafe inherited Git fixture controls: " + ", ".join(blocked)
            + ". Rerun without them: env "
            + " ".join("-u " + name for name in blocked) + " ./run.sh tests"
        )


def scrub_blocked_git_environment(environment=None):
    """Remove blocked Git controls from ``environment`` and return what was removed.

    Fixture subprocesses inherit ``os.environ``. Removing the variables that can
    redirect Git to another repository or object store keeps ``git init`` and
    ``git add`` operating on the temporary directory even when a caller (a shell
    profile, an editor, or a CI wrapper) exported them.
    """
    environment = os.environ if environment is None else environment
    removed = {}
    for name in _blocked_git_names(environment):
        removed[name] = environment.pop(name)
    return removed


class GitFixtureTests(unittest.TestCase):
    def setUp(self):
        super().setUp()
        self._scrubbed_git_environment = scrub_blocked_git_environment()

    def tearDown(self):
        os.environ.update(self._scrubbed_git_environment)
        super().tearDown()
