import pytest

import calc


# ---------- letter_grade ----------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"), (95.5, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"), (30, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------- gpa ----------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85], 3.5),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 59.99], pytest.approx(8 / 3)),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == expected


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("bad", [[-1], [101], [90, 101], [-5, 80]])
def test_gpa_invalid_score_raises(bad):
    with pytest.raises(ValueError):
        calc.gpa(bad)


# ---------- scholarship ----------

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% tier boundaries
        (3.8, 15, False, 100),
        (4.0, 30, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        # 70% tier boundaries
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        # 50% tier boundaries
        (3.0, 0, False, 50),
        (3.0, 20, False, 50),
        (2.99, 20, False, 0),
        (0, 0, False, 0),
        # violation always 0
        (4.0, 30, True, 0),
        (3.5, 12, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 10), (4.01, 10), (-1, -1), (3.5, -1), (5, 15)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# ---------- total_score ----------

def test_total_score_sum():
    assert calc.total_score(8, 35, 7, 9, 25) == 84


def test_total_score_min_and_max():
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_always_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15),      # att < 0
        (10.01, 20, 5, 5, 15),   # att > 10
        (5, -1, 5, 5, 15),       # lab < 0
        pytest.param((5, 40.01, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — КОД буруу (нуугдсан алдаа)")),  # AI1 олсон алдаа; lab > 40
        pytest.param((5, 41, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — КОД буруу (нуугдсан алдаа)")),  # AI1 олсон алдаа; lab > 40
        pytest.param((5, 50, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — КОД буруу (нуугдсан алдаа)")),  # AI1 олсон алдаа; lab 50 would allow total > 100
        (5, 20, -1, 5, 15),      # quiz1 < 0
        (5, 20, 11, 5, 15),      # quiz1 > 10
        (5, 20, 5, -1, 15),      # quiz2 < 0
        (5, 20, 5, 11, 15),      # quiz2 > 10
        (5, 20, 5, 5, -1),       # exam < 0
        (5, 20, 5, 5, 30.01),    # exam > 30
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — КОД буруу (нуугдсан алдаа)")
def test_total_score_never_exceeds_100_even_with_lab_overflow():
    # Max legal att/quiz/exam with lab just over its 40 limit must be rejected,
    # not silently produce a total above 100.
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)


# ---------- Нэмэлт: хөвөгч таслалын зааг ----------

@pytest.mark.parametrize(
    "score, expected",
    [
        (89.99999999999999, "B"),
        (79.99999999999999, "C"),
        (69.99999999999999, "D"),
        (59.99999999999999, "F"),
        (90.00000000000001, "A"),
        (100.0, "A"),
        (0.0, "F"),
        (-0.0, "F"),
    ],
)
def test_letter_grade_float_edges(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [100.00000000000001, -1e-12, float("inf"), float("-inf")])
def test_letter_grade_float_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_float_edges():
    assert calc.gpa([89.99999999999999, 59.99999999999999]) == 1.5
    assert calc.gpa([90.0, 80.0, 70.0, 60.0]) == 2.5


# ---------- Нэмэлт: scholarship-ийн зааг ----------

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (0, 0, False, 0),
        (0.0, 0.0, True, 0),
        (4, 0, False, 50),
        (4, 11, False, 50),
        (4, 12, False, 70),
        (4, 14.99, False, 70),
        (4, 15, False, 100),
        (4, 0, True, 0),
        (0, 30, False, 0),
        (2.9999999999999996, 30, False, 0),
        (3.0000000000000004, 0, False, 50),
        (3.4000000000000004, 12, False, 70),
        (3.8000000000000003, 15, False, 100),
    ],
)
def test_scholarship_extra_edges(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val", [4.000000000000001, -1e-15])
def test_scholarship_gpa_float_out_of_range(gpa_val):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, 10, False)


# ---------- Нэмэлт: total_score-ийн талбар бүрийн зааг ----------

_MAX = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
_FIELDS = list(_MAX)


def _call(**overrides):
    base = {k: 0 for k in _FIELDS}
    base.update(overrides)
    return calc.total_score(**base)


@pytest.mark.parametrize("field", _FIELDS)
def test_total_score_field_exact_zero(field):
    assert _call(**{field: 0}) == 0


@pytest.mark.parametrize("field", _FIELDS)
def test_total_score_field_exact_max(field):
    assert _call(**{field: _MAX[field]}) == _MAX[field]


@pytest.mark.parametrize(
    "field",
    [f if f != "lab" else pytest.param(f, marks=pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — КОД буруу (нуугдсан алдаа)")) for f in _FIELDS],
)
def test_total_score_field_just_above_max_raises(field):
    with pytest.raises(ValueError):
        _call(**{field: _MAX[field] + 0.01})


@pytest.mark.parametrize("field", _FIELDS)
def test_total_score_field_just_below_zero_raises(field):
    with pytest.raises(ValueError):
        _call(**{field: -0.01})


def test_total_score_float_inputs():
    assert calc.total_score(9.5, 38.25, 7.5, 8.75, 27.5) == pytest.approx(91.5)
    assert calc.total_score(10.0, 40.0, 10.0, 10.0, 30.0) == 100.0
    assert calc.total_score(0.0, 0.0, 0.0, 0.0, 0.0) == 0.0
