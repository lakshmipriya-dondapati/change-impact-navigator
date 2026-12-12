"""Allow the program to be started with ``python -m change_impact_navigator``."""

from change_impact_navigator.cli import main


if __name__ == "__main__":
    raise SystemExit(main())
