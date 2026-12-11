"""Хэсэг B — Hypothesis-ийн шинж чанарт суурилсан тестүүд (calc.py-гийн толгойн спецификаци = oracle).

Ашигласан шинж чанарын төрлүүд (Лекц 13-ын каталог):
  [ГО]  гаралтын олонлог        — үр дүн зөвшөөрөгдсөн утгуудын олонлогт багтана
  [МИ]  муж / инвариант         — үр дүн тодорхой мужид үргэлж байна
  [АГ]  алдааны гэрээ           — хүчингүй оролтод ValueError
  [МО]  монотон                 — оролт өсөхөд гаралт буурахгүй
  [МЕ]  метаморф                — оролтыг хувиргахад гаралт таамаглахуйц өөрчлөгдөнө
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# --- Туслах стратегиуд -------------------------------------------------------
GRADES = {"A", "B", "C", "D", "F"}
valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)


def in_range(lo, hi):
    return st.floats(min_value=lo, max_value=hi, allow_nan=False)


def out_of_range(lo, hi):
    """Спекийн мужаас ДООД БА ДЭЭД талд гарсан утга (өргөн муж)."""
    below = st.floats(min_value=-1e6, max_value=lo, exclude_max=True, allow_nan=False)
    above = st.floats(min_value=hi, max_value=1e6, exclude_min=True, allow_nan=False)
    return st.one_of(below, above)


# total_score-ийн талбар бүрийн спекийн муж (calc.py-гийн docstring)
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
valid = {name: in_range(lo, hi) for name, (lo, hi) in SPEC.items()}


# =============================================================================
# letter_grade
# =============================================================================
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):  # [ГО]
    assert calc.letter_grade(score) in GRADES


@given(a=valid_score, b=valid_score)
def test_letter_grade_monotone(a, b):  # [МО]
    order = "FDCBA"
    lo, hi = min(a, b), max(a, b)
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


@given(score=out_of_range(0, 100))
def test_letter_grade_rejects_out_of_range(score):  # [АГ]
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# =============================================================================
# gpa
# =============================================================================
@given(scores=st.lists(valid_score, min_size=1, max_size=30))
def test_gpa_between_0_and_4(scores):  # [МИ]
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(valid_score, min_size=1, max_size=30), data=st.data())
def test_gpa_permutation_invariant(scores, data):  # [МЕ] эрэмбэ солиход голч өөрчлөгдөхгүй
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


@given(scores=st.lists(valid_score, min_size=1, max_size=30), k=st.integers(1, 5))
def test_gpa_duplicate_list_same(scores, k):  # [МЕ] жагсаалтыг k удаа давтахад голч ижил
    assert calc.gpa(scores * k) == pytest.approx(calc.gpa(scores))


def test_gpa_empty_raises():  # [АГ]
    with pytest.raises(ValueError):
        calc.gpa([])


# =============================================================================
# scholarship
# =============================================================================
gpa_val = in_range(0, 4)
credits = st.integers(min_value=0, max_value=200)


@given(g=gpa_val, c=credits, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):  # [ГО]
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


@given(g=gpa_val, c=credits)
def test_scholarship_violation_gives_zero(g, c):  # [ГО] зөрчилтэй бол үргэлж 0
    assert calc.scholarship(g, c, True) == 0


@given(g1=gpa_val, g2=gpa_val, c1=credits, c2=credits)
def test_scholarship_monotone(g1, g2, c1, c2):  # [МО] голч ба кредит өсөхөд тэтгэлэг буурахгүй
    lo = calc.scholarship(min(g1, g2), min(c1, c2), False)
    hi = calc.scholarship(max(g1, g2), max(c1, c2), False)
    assert lo <= hi


@given(g=out_of_range(0, 4), c=credits, v=st.booleans())
def test_scholarship_rejects_bad_gpa(g, c, v):  # [АГ]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


@given(g=gpa_val, c=st.integers(max_value=-1), v=st.booleans())
def test_scholarship_rejects_negative_credits(g, c, v):  # [АГ]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# =============================================================================
# total_score
# =============================================================================
@given(**valid)
def test_total_score_between_0_and_100(att, lab, quiz1, quiz2, exam):  # [МИ]
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


@given(**valid)
def test_total_score_is_sum(att, lab, quiz1, quiz2, exam):  # [МЕ] quiz1, quiz2-г солиход үр дүн ижил
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(
        calc.total_score(att, lab, quiz2, quiz1, exam)
    )


# --- АЛДААНЫ ГЭРЭЭ: талбар бүрд НЭГ талбар мужаас гадуур (доод БА дээд), бусад нь мужид ---
def _check_field_rejected(field, bad, others):
    args = dict(others)
    args[field] = bad
    with pytest.raises(ValueError):
        calc.total_score(**args)


@given(bad=out_of_range(*SPEC["att"]), lab=valid["lab"], quiz1=valid["quiz1"],
       quiz2=valid["quiz2"], exam=valid["exam"])
def test_total_score_rejects_bad_att(bad, lab, quiz1, quiz2, exam):  # [АГ]
    _check_field_rejected("att", bad, dict(lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam))


@given(bad=st.floats(min_value=-1e6, max_value=0, exclude_max=True, allow_nan=False),
       att=valid["att"], quiz1=valid["quiz1"], quiz2=valid["quiz2"], exam=valid["exam"])
def test_total_score_rejects_negative_lab(bad, att, quiz1, quiz2, exam):  # [АГ] доод тал тусдаа: xfail-д дарагдахгүй
    _check_field_rejected("lab", bad, dict(att=att, quiz1=quiz1, quiz2=quiz2, exam=exam))


@pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — lab 40<x<=50 ValueError өгөхгүй")
@given(bad=out_of_range(*SPEC["lab"]), att=valid["att"], quiz1=valid["quiz1"],
       quiz2=valid["quiz2"], exam=valid["exam"])
@example(bad=41.0, att=0.0, quiz1=0.0, quiz2=0.0, exam=0.0)  # Hypothesis-ийн хумисан сөрөг жишээ
def test_total_score_rejects_bad_lab(bad, att, quiz1, quiz2, exam):  # [АГ]
    _check_field_rejected("lab", bad, dict(att=att, quiz1=quiz1, quiz2=quiz2, exam=exam))


@given(bad=out_of_range(*SPEC["quiz1"]), att=valid["att"], lab=valid["lab"],
       quiz2=valid["quiz2"], exam=valid["exam"])
def test_total_score_rejects_bad_quiz1(bad, att, lab, quiz2, exam):  # [АГ]
    _check_field_rejected("quiz1", bad, dict(att=att, lab=lab, quiz2=quiz2, exam=exam))


@given(bad=out_of_range(*SPEC["quiz2"]), att=valid["att"], lab=valid["lab"],
       quiz1=valid["quiz1"], exam=valid["exam"])
def test_total_score_rejects_bad_quiz2(bad, att, lab, quiz1, exam):  # [АГ]
    _check_field_rejected("quiz2", bad, dict(att=att, lab=lab, quiz1=quiz1, exam=exam))


@given(bad=out_of_range(*SPEC["exam"]), att=valid["att"], lab=valid["lab"],
       quiz1=valid["quiz1"], quiz2=valid["quiz2"])
def test_total_score_rejects_bad_exam(bad, att, lab, quiz1, quiz2):  # [АГ]
    _check_field_rejected("exam", bad, dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2))
