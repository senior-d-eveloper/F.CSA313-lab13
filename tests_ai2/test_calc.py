"""Pytest tests for calc.py, written against the specification in its docstring."""

import pytest

import calc


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
    ids=lambda v: str(v),
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101], ids=str)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4.0),
        ([0], 0.0),
        ([95, 85], 3.5),                          # A, B
        ([95, 75, 65, 10], (4 + 2 + 1 + 0) / 4),  # A, C, D, F
        ([90, 80, 70, 60, 50], 2.0),              # A, B, C, D, F
        ([85, 85, 85], 3.0),                      # all B
    ],
    ids=["single-A", "single-F", "A-B", "mixed-4", "mixed-5", "all-B"],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_propagates_value_error():
    with pytest.raises(ValueError):
        calc.gpa([90, 101])


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        # 100 tier: gpa >= 3.8 and credits >= 15
        (3.8, 15, 100),
        (4.0, 20, 100),
        # 70 tier: gpa >= 3.4 and credits >= 12
        (3.8, 14, 70),
        (3.79, 15, 70),
        (3.8, 12, 70),
        (3.4, 12, 70),
        # 50 tier: gpa >= 3.0
        (3.8, 11, 50),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        # nothing
        (2.99, 30, 0),
        (0, 0, 0),
    ],
    ids=[
        "100-at-threshold",
        "100-max",
        "70-credits-just-below-100",
        "70-gpa-just-below-100",
        "70-at-credit-threshold",
        "70-at-gpa-threshold",
        "50-credits-just-below-70",
        "50-gpa-at-threshold-low-credits",
        "50-gpa-just-below-70",
        "50-at-gpa-threshold",
        "0-gpa-just-below-50",
        "0-zero",
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(4.0, 20), (3.8, 15), (3.4, 12), (3.0, 12)],
    ids=["top", "100-tier", "70-tier", "50-tier"],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.1, 10, False),
        (4.1, 10, False),
        (3.5, -1, False),
        (4.5, 10, True),
    ],
    ids=["gpa-below-0", "gpa-above-4", "credits-negative", "invalid-gpa-with-violation"],
)
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

def test_total_score_full_marks_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_all_zero_is_0():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_typical_values():
    assert calc.total_score(8, 35, 9, 7, 25) == 84


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (11, 0, 0, 0, 0),     # attendance over max
        (-1, 0, 0, 0, 0),     # attendance under min
        (0, 41, 0, 0, 0),     # lab over max (spec: 40)
        (0, 50, 0, 0, 0),     # lab at implementation's wrong max
        (0, -1, 0, 0, 0),     # lab under min
        (0, 0, 11, 0, 0),     # quiz1 over max
        (0, 0, -1, 0, 0),     # quiz1 under min
        (0, 0, 0, 11, 0),     # quiz2 over max
        (0, 0, 0, -1, 0),     # quiz2 under min
        (0, 0, 0, 0, 31),     # exam over max
        (0, 0, 0, 0, -1),     # exam under min
    ],
    ids=[
        "att-over", "att-under", "lab-41", "lab-50", "lab-under",
        "quiz1-over", "quiz1-under", "quiz2-over", "quiz2-under",
        "exam-over", "exam-under",
    ],
)
def test_total_score_component_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (10, 40, 0, 0, 0),    # lab at max
        (0, 0, 10, 10, 0),    # both quizzes at max
        (0, 0, 0, 0, 30),     # exam at max
        (10, 0, 0, 0, 0),     # attendance at max
    ],
    ids=["lab-max", "quizzes-max", "exam-max", "att-max"],
)
def test_total_score_component_at_max_is_valid(att, lab, quiz1, quiz2, exam):
    expected = att + lab + quiz1 + quiz2 + exam
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected
    assert 0 <= expected <= 100
