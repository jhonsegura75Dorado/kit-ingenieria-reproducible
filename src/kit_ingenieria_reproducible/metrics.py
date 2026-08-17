def calculate_approval_rate(approved: int, total: int) -> float:
    """Calculate the approved transaction rate between 0 and 1."""

    if approved < 0 or total < 0:
        raise ValueError("Transaction counts cannot be negative.")

    if approved > total:
        raise ValueError("Approved transactions cannot exceed total transactions.")

    if total == 0:
        return 0.0

    return approved / total
