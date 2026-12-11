#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_46 = calc_.letter_grade(score=True)
    assert var_46 == "F"


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"O\x9dy\n*%\xac=\xf0\t\xba\x81\x9e\xf6{\x13")


def test_3():
    var_10 = calc_.gpa(scores=(False, False))
    assert var_10 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_4():
    with pytest.raises(ValueError):
        calc_.total_score(att=1, lab=1593.19, quiz1=set(), quiz2=-1864, exam=[True])


def test_5():
    var_21 = dict
    with pytest.raises(ValueError):
        calc_.total_score(att=242.94, lab=None, quiz1=var_21, quiz2=None, exam=var_21)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"U\x07\x9c\xcf\x16&\x11")


def test_7():
    var_25 = calc_.scholarship(gpa_val=3.8, credits=694, has_violation=False)
    assert var_25 == 100
    var_106 = calc_.letter_grade(score=var_25)
    assert var_106 == "A"


def test_8():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    var_44 = calc_.scholarship(
        gpa_val=var_25,
        credits=var_25,
        has_violation=(
            -2929,
            1723.37,
            "Ирц 0-10 хоорондDBDОноо 0-100 хооронд байх ёстой: ",
        ),
    )
    assert var_44 == 0
    var_48 = lambda *args, **kwargs: 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1937.53, lab=var_48, quiz1=var_48, quiz2=var_25, exam=var_48
        )


def test_9():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0


def test_10():
    var_2 = calc_.letter_grade(score=True)
    assert var_2 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=355, credits=-3466, has_violation=var_2)


def test_11():
    var_25 = calc_.scholarship(gpa_val=3.8, credits=694, has_violation=False)
    assert var_25 == 100
    with pytest.raises(ValueError):
        calc_.gpa(scores=(-6109,))


@pytest.mark.xfail(strict=True)
def test_12():
    var_25 = calc_.scholarship(gpa_val=1, credits=False, has_violation={})
    assert var_25 == 0
    var_97 = calc_.gpa(scores={3, False, 60})
    assert var_97 == pytest.approx(0.3333333333333333, abs=0.01, rel=0.01)
    var_98 = calc_.gpa
    calc_.scholarship(
        gpa_val=var_98,
        credits="D`L@e`Fu\t'hwW\x0b[K)k",
        has_violation=[False, "Лаб 0-40 хоорондFAFБуруу оролтFБуруу оролт"],
    )


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-3354,
            credits=lambda *args, **kwargs: "VM\x0bsL\x0cy`8\x0b|jv[",
            has_violation=157,
        )


def test_14():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_25, credits=-815.94, has_violation=var_25)


def test_15():
    var_25 = calc_.scholarship(gpa_val=1, credits=1724, has_violation={})
    assert var_25 == 0
    var_66 = calc_.total_score(
        att=False, lab=var_25, quiz1=var_25, quiz2=var_25, exam=var_25
    )
    assert var_66 == 0


def test_16():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_25, lab=var_25, quiz1=var_25, quiz2=319, exam=None)


def test_17():
    var_25 = calc_.scholarship(gpa_val=1, credits=1724, has_violation={})
    assert var_25 == 0


def test_18():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_25,
            lab=-834.69,
            quiz1=set,
            quiz2=lambda *args, **kwargs: False,
            exam=var_25,
        )


def test_19():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_25,
            lab=var_25,
            quiz1=-403,
            quiz2={"Оноо 0-100 хооронд байх ёстой: ": -1029.36, "A": 1},
            exam=var_25,
        )


def test_20():
    var_25 = calc_.scholarship(gpa_val=True, credits=2695.87, has_violation="U]\tVt")
    assert var_25 == 0
    var_44 = calc_.scholarship(gpa_val=var_25, credits=var_25, has_violation=var_25)
    assert var_44 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_25, lab=var_25, quiz1=var_44, quiz2=0, exam=-543)


def test_21():
    var_25 = calc_.scholarship(gpa_val=3.8, credits=694, has_violation=False)
    assert var_25 == 100
    var_102 = calc_.scholarship(gpa_val=False, credits=var_25, has_violation=[])
    assert var_102 == 0
    var_103 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_102, lab=var_102, quiz1=422.01, quiz2=var_103, exam=var_25
        )


def test_22():
    var_25 = calc_.scholarship(gpa_val=1, credits=1724, has_violation={})
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_25, lab=var_25, quiz1=var_25, quiz2=-77.0, exam=var_25
        )


def test_23():
    var_25 = calc_.scholarship(gpa_val=1, credits=1724, has_violation={})
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_25, lab=var_25, quiz1=False, quiz2=var_25, exam=2017)


def test_24():
    var_25 = calc_.scholarship(gpa_val=1, credits=False, has_violation={})
    assert var_25 == 0
    var_89 = calc_.scholarship(gpa_val=3, credits=var_25, has_violation=var_25)
    assert var_89 == 50


def test_25():
    var_25 = calc_.scholarship(gpa_val=3.8, credits=694, has_violation=False)
    assert var_25 == 100
