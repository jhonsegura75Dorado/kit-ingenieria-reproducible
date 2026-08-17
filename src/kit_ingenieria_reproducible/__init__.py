from kit_ingenieria_reproducible.metrics import calculate_approval_rate


def main() -> None:
    rate = calculate_approval_rate(approved=80, total=100)
    print(f"Approval rate: {rate:.1%}")
