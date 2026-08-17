import pytest

from kit_ingenieria_reproducible import main
from kit_ingenieria_reproducible.domain.metrics import calculate_approval_rate


@pytest.mark.parametrize(
    ("approved", "total", "expected"),
    [
        (8, 10, 0.8),
        (0, 10, 0.0),
        (0, 0, 0.0),
        (10, 10, 1.0),
    ],
)
def test_calculate_approval_rate(
    approved: int,
    total: int,
    expected: float,
) -> None:
    result = calculate_approval_rate(approved, total)

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    ("approved", "total"),
    [
        (-1, 10),
        (1, -1),
        (11, 10),
    ],
)
def test_calculate_approval_rate_rejects_invalid_counts(
    approved: int,
    total: int,
) -> None:
    with pytest.raises(ValueError):
        calculate_approval_rate(approved, total)


def test_main_prints_approval_rate(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main()

    captured = capsys.readouterr()

    assert captured.out == "Approval rate: 80.0%\n"
