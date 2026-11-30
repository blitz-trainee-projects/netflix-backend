"""Run import-linter contracts from the project's .importlinter file.

Uses the import-linter library directly instead of the lint-imports.exe
launcher, so it runs on machines where that launcher is blocked by
Application Control. Usage (from the project root):

    .venv\\Scripts\\python.exe scripts\\lint_imports.py
"""

import sys

from importlinter.cli import lint_imports

if __name__ == "__main__":
    sys.exit(lint_imports())
