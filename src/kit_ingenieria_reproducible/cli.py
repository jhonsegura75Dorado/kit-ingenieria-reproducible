import logging

from kit_ingenieria_reproducible.config import load_settings
from kit_ingenieria_reproducible.domain.metrics import calculate_approval_rate


def main() -> None:
    """Run the command-line application."""

    settings = load_settings()
    logging.basicConfig(level=settings.log_level.value)

    rate = calculate_approval_rate(approved=80, total=100)
    print(f"Approval rate: {rate:.1%}")
