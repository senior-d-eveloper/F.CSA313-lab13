# Лаборатори №13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

**Овог нэр:** Үнэнхүү
**Оюутны код:** B200910012
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

```
$ python3 --version
Python 3.12.3

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Орчин: Ubuntu Linux, `python3.12 -m venv venv && pip install -r requirements.txt`.
`calc.py` өөрчлөгдөөгүй (`git diff Starter HEAD -- calc.py` хоосон).

Дахин ажиллуулах:
```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
pytest                      # 266 passed, 9 xfailed (results/pytest-all.txt)
```

---

## Нуугдсан алдаа (дүгнэлтээс урьдчилж)

Спецификаци: `total_score` — «лаб 0-40; гадуур бол ValueError; буцаах утга ҮРГЭЛЖ 0-100».
Код (`calc.py:63`): `if lab < 0 or lab > 50:` — дээд зааг **40 биш 50**. Иймд `lab ∈ (40, 50]` үед
ValueError гарахгүй, `total_score(10, 50, 10, 10, 30) == 110` буюу 0-100 инвариант ч зөрчигдөнө.
Алдааны мессеж нь «Лаб 0-40 хооронд» гэж зөв бичигдсэн тул кодыг «зөв» мэт харагдуулна.

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

Команд: `pynguin -v --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60`
(`-v` нь лог дээр хамралт, мутацийн статистик харуулахын тулд нэмсэн).

| Файл | Агуулга |
|---|---|
| `results/pynguin-run.txt` | Pynguin-ийн бүтэн лог (26 тест бичсэн, хайлтын дотоод branch coverage 0.927) |
| `results/pytest-pynguin.txt` | `25 passed, 1 xfailed`, Missing: мөр 53 |
| `results/cov-pynguin.json`, `results/covpct-pynguin.txt` | **Line 38/39 = 97.4%  Branch 29/30 = 96.7%** |

Дутуу хамралт: мөр 53 (`return 70` — gpa ≥ 3.4 ба credits ≥ 12, гэхдээ 3.8/15-аас доош) нэг ч тестэд хүрээгүй.

### Тестүүдийн ажиглалт

```python
def test_7():
    var_25 = calc_.scholarship(gpa_val=3.8, credits=694, has_violation=False)
    assert var_25 == 100
    var_106 = calc_.letter_grade(score=var_25)
    assert var_106 == "A"
```
Assertion нь «одоо код юу буцааж байна» гэдгийг л тэмдэглэсэн (regression oracle). 694 кредит гэх мэт
бодит бус утга, нэг функцийн гаралтыг өөр функцэд дамжуулсан (тэтгэлгийн хэмжээг оноо болгож) утгагүй гинж —
хүн ингэж бичихгүй. Тестийн нэр (`test_7`), хувьсагчийн нэр (`var_25`) юуг шалгаж байгааг огт хэлэхгүй.

```python
def test_0():
    var_46 = calc_.letter_grade(score=True)
    assert var_46 == "F"
```
`True` (= 1) оноо гэж дамжуулж «F» гэдгийг баталсан. Хүн бичсэн тест бол зааг утга (59.99, 60, 89.99, 90)
сонгож, спецификацаас гаргасан хүлээгдэж буй утгыг тавина; Pynguin зааг утгыг санаатай сонгодоггүй.

```python
def test_15():
    var_25 = calc_.scholarship(gpa_val=1, credits=1724, has_violation={})
    assert var_25 == 0
    var_66 = calc_.total_score(att=False, lab=var_25, quiz1=var_25, quiz2=var_25, exam=var_25)
    assert var_66 == 0
```
`total_score`-ийн хүчинтэй замыг зөвхөн бүх талбар 0 үед л шалгасан. `pytest.raises(ValueError)` бүхий
тестүүд (test_4, test_5, test_16 …) ихэнхдээ `None`, `set()`, `lambda`-г дамжуулж эхний нөхцлийн аль нэгэнд
унагаасан — аль талбарын хязгаар шалгагдсан нь тодорхойгүй.

### `@pytest.mark.xfail(strict=True)` — яагаад тавьсан бэ?

```python
@pytest.mark.xfail(strict=True)
def test_12():
    # (эхний 4 мөр — scholarship, gpa дуудлага — товчилсон)
    var_98 = calc_.gpa
    calc_.scholarship(gpa_val=var_98, credits="D`L@e`Fu\t'hwW\x0b[K)k", has_violation=[False, "Лаб 0-40 хоорондFAFБуруу оролтFБуруу оролт"])
```
`gpa_val`-д **функц** (`calc.gpa`) дамжуулсан тул `gpa_val < 0` харьцуулалт
`TypeError: '<' not supported between instances of 'function' and 'int'` өгнө. Pynguin
ValueError-ээс өөр, «хүлээгдээгүй» exception гарсныг `pytest.raises`-ээр биш xfail-ээр тэмдэглэдэг.
Энэ нь **алдаа олсон гэсэн үг биш** — спецификаци `gpa_val`-д функц ирэхийг тодорхойлоогүй, Python-д
төрлийн буруу оролтод TypeError гарах нь хэвийн зан төлөв.

### Асуулт: Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 26 тестийн аль нь ч `lab`-ыг (40, 50] мужид өгөөгүй; `total_score`-ийн буцаасан утгыг шалгасан
цорын ганц тест (test_15) нь бүх талбар 0. Pynguin-ий assertion-ууд одоогийн зан төлөвийг хуулдаг тул
спецификацитай тулгах oracle байхгүй — хэрэв `total_score(0, 45, 0, 0, 0)` дуудсан бол `assert var == 45`
гэж алдаатай зан төлөвийг «зөв» болгон бичих байсан. Энэ ажиллуулалтад тийм тест үүсээгүй (тиймээс иш татах
тест байхгүй), гэвч зарчмын хувьд Pynguin алдааг «хамгаалах» эрсдэлтэй. 97% хамралт нь мөр, салаа
ажилласныг л харуулна: `lab > 50` салааг `lab=1593.19`-ээр ажиллуулсан ч 40-50 хоорондох «буруу хүлээн
авалт»-ыг шалгах oracle байгаагүй.

---

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py` — **20 шинж чанар, 5 өөр төрөл**:

| Төрөл | Шинж чанарууд |
|---|---|
| Гаралтын олонлог | `letter_grade ∈ {A..F}`, `scholarship ∈ {0,50,70,100}`, зөрчилтэй → 0 |
| Муж / инвариант | `0 ≤ gpa ≤ 4`, хүчинтэй оролтод `0 ≤ total_score ≤ 100` |
| Монотон | `letter_grade` оноо өсөхөд буурахгүй; `scholarship` gpa ба кредит өсөхөд буурахгүй |
| Метаморф | gpa эрэмбэ солиход ижил; жагсаалтыг k удаа давтахад ижил; quiz1↔quiz2 солиход total ижил |
| Алдааны гэрээ | letter_grade, scholarship (gpa, credits), gpa([]), **total_score талбар бүрд тусдаа** |

`total_score`-ийн алдааны гэрээ: талбар бүрд НЭГ талбарыг `out_of_range(lo, hi)` стратегиар (доод тал
`[-1e6, lo)` БА дээд тал `(hi, 1e6]`) үүсгэж, бусад 4 талбарыг өөрсдийн хүчинтэй мужаас авсан
(`test_total_score_rejects_bad_att/lab/quiz1/quiz2/exam`).

### Унасан гаралт ба хумисан сөрөг жишээ (`results/hypothesis-bug.txt`)

```
FAILED tests_hypothesis/test_properties.py::test_total_score_rejects_bad_lab
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_rejects_bad_lab(
E           # The test always failed when commented parts were varied together.
E           bad=41.0,
E           att=0.0,  # or any other generated value
E           quiz1=0.0,  # or any other generated value
E           quiz2=0.0,  # or any other generated value
E           exam=0.0,  # or any other generated value
E       )
E       Explanation:
E           These lines were always and only run by failing test cases:
E               /home/user/F.CSA313-lab13/calc.py:64
========================= 1 failed, 18 passed in 2.06s =========================
```

Тайлбар: `total_score(att=0, lab=41.0, quiz1=0, quiz2=0, exam=0)`. Спецификаци «лаб 0-40; гадуур бол
ValueError» гэсэн тул 41.0 нь ValueError өгөх ёстой, харин код 41 буцаасан (`calc.py:63`-ын `lab > 50`
нөхцөл худал, `calc.py:64` — return мөр — ажилласан). Hypothesis `lab`-ыг 41.0 хүртэл хумисан бөгөөд
«бусад талбар ямар ч утгатай байсан унасан» гэж тайлбарласан нь алдаа зөвхөн `lab`-аас шалтгаалж буйг
харуулна.

### Сөрөг жишээг тогтоосон (B2)

```python
@pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг, спек 0-40 — lab 40<x<=50 ValueError өгөхгүй")
@given(bad=out_of_range(*SPEC["lab"]), ...)
@example(bad=41.0, att=0.0, quiz1=0.0, quiz2=0.0, exam=0.0)  # Hypothesis-ийн хумисан сөрөг жишээ
def test_total_score_rejects_bad_lab(...):
```

`.hypothesis/` gitignore-д байгаа тул `@example` нь багшийн clone дээр ч алдааг ЗААВАЛ давтана;
`strict=True` нь алдаа засагдвал XPASS → улаан болгоно. Xfail тест эхний `@example` дээрээ унаж зогсдог
тул `lab < 0` салааг (`calc.py:63` raise) хамруулахын тулд доод талыг тусад нь
`test_total_score_rejects_negative_lab` (ногоон) шинжээр шалгасан.

| Файл | Үр дүн |
|---|---|
| `results/pytest-hypothesis.txt` | `19 passed, 1 xfailed` |
| `results/cov-hypothesis.json`, `results/covpct-hypothesis.txt` | **Line 39/39 = 100.0%  Branch 30/30 = 100.0%** |

---

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Загвар | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Claude Haiku 5.5 (`claude-haiku-5-5`) |
| Хэрэгсэл | Claude Code доторх шинэ, контекстгүй агент | Claude Code доторх шинэ, контекстгүй агент |
| Огноо | 2026-12-11 | 2026-12-11 |
| Prompt | `prompts/ai1.md` | `prompts/ai2.md` |
| Багц | `tests_ai1/test_calc.py` | `tests_ai2/test_calc.py` |

Хоёр AI хоёулаа зөвхөн `calc.py`-г (docstring-спецификацитай нь) харж бичсэн; бусад тест, хэсэг A/B-г
хараагүй. AI-гийн бичсэн файлыг шууд хуулсан, миний оруулсан өөрчлөлт нь зөвхөн доорх xfail тэмдэглэгээ.

### Улаан тестүүдийн ангилал (засварын бүртгэл)

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| AI1 `test_total_score_out_of_range_raises[args3]` `(5, 40.01, 5, 5, 15)` | `DID NOT RAISE ValueError` | **Код** (спек: лаб 0-40) | `pytest.param(..., marks=xfail(strict=True))` |
| AI1 `test_total_score_out_of_range_raises[args4]` `(5, 41, 5, 5, 15)` | `DID NOT RAISE ValueError` | **Код** | xfail(strict=True) |
| AI1 `test_total_score_out_of_range_raises[args5]` `(5, 50, 5, 5, 15)` | `DID NOT RAISE ValueError` | **Код** | xfail(strict=True) |
| AI1 `test_total_score_never_exceeds_100_even_with_lab_overflow` `(10, 41, 10, 10, 30)` → 101 | `DID NOT RAISE ValueError` | **Код** (0-100 инвариант ч зөрчигдсөн) | xfail(strict=True) |
| AI1 `test_total_score_field_just_above_max_raises[lab]` (давталтаас, lab=40.01) | `DID NOT RAISE ValueError` | **Код** | xfail(strict=True) |
| AI2 `test_total_score_component_out_of_range_raises[lab-41]` `(0, 41, 0, 0, 0)` | `DID NOT RAISE ValueError` | **Код** | xfail(strict=True) |
| AI2 `test_total_score_component_out_of_range_raises[lab-50]` `(0, 50, 0, 0, 0)` | `DID NOT RAISE ValueError` | **Код** | xfail(strict=True) |

**AI hallucination: 0.** Аль ч AI спецификацийг зөрчсөн хүлээлт бичээгүй — бүх улаан тест кодын алдааг
барьсан тул нэгийг нь ч устгаагүй. AI1 нь давталтын үеэр `59.99999999999999 + 1e-14` (= 60.0 болж
хөрвөх тул «F» хүлээлт буруу болох) кейсийг өөрөө хассан гэж тайлагнасан — өөрөөр хэлбэл
hallucination-ыг бичих шатандаа шүүсэн. Хоёр AI хоёулаа тайлбартаа «код `lab > 50` гэж шалгаж байгаа
нь спецификацийн 40-тэй зөрж байна» гэж шууд хэлсэн.

### Хэмжүүрээр давталт (`results/covpct-ai.txt`)

Хоёр AI-гийн анхны багц аль хэдийн 100% хамралттай (Missing багана хоосон). Иймд давталтад «Missing
хоосон, хамралтад харагддаггүй зай — хөвөгч таслалын зааг, scholarship-ийн 0/4/кредит 0 зааг,
total_score-ийн талбар бүрийн яг 0 ба дээд зааг» гэсэн мэдээлэл өгч нэмэлт тест бичүүлсэн.

| | Тест (өмнө) | Хамралт өмнө (`cov-aiN-before.json`) | Тест (дараа) | Хамралт дараа (`cov-aiN-after.json`) |
|---|---|---|---|---|
| AI 1 | 74 (70 passed, 4 failed) | Line 39/39 = 100.0%, Branch 30/30 = 100.0% | 123 (118 passed, 5 xfailed) | Line 39/39 = 100.0%, Branch 30/30 = 100.0% |
| AI 2 | 61 (59 passed, 2 failed) | Line 39/39 = 100.0%, Branch 30/30 = 100.0% | 106 (104 passed, 2 xfailed) | Line 39/39 = 100.0%, Branch 30/30 = 100.0% |

Хамралт өөрчлөгдөөгүй (дээд хязгаартаа байсан), харин давталт AI1-д алдааг барих 5 дахь тест
(`lab=40.01`) нэмсэн. Хамралт 100% болсон үед дараагийн давталтыг хамралтаар биш mutation score-оор
(доор) удирдах нь илүү утгатай.

### Асуулт: AI нуугдсан алдааг олсон уу?

**Тийм, хоёулаа.** Учир нь хоёуланд нь спецификаци (docstring) өгсөн: «лаб 0-40» гэсэн бичвэр ба
`lab > 50` код хоёрын зөрүүг LLM шууд уншиж харьцуулдаг. Хэрэв зөвхөн кодыг (docstring-гүй) өгсөн бол
AI кодоос хүлээлтээ гаргаж (`lab=45 → 45` гэх мэт), Pynguin шиг алдааг «зөв» гэж баталгаажуулах байсан —
oracle нь спецификациас л ирнэ.

---

## Харьцуулалт ба дүгнэлт

Тоо бүр `results/cov-*.json`-оос `covpct.py`-гоор (AI-д давталтын дараах `cov-aiN-after.json`).

| Арга | Тест | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|---|
| Pynguin | 26 (25 passed, 1 xfailed) | 97.4% (38/39) | 96.7% (29/30) | **Үгүй** — lab 40-50 мужийг хэзээ ч өгөөгүй, oracle нь одоогийн зан төлөв |
| Hypothesis | 20 (19 passed, 1 xfailed) | 100.0% (39/39) | 100.0% (30/30) | **Тийм** — `lab=41.0` (хумисан сөрөг жишээ) |
| AI 1 (Claude Sonnet 5.5) | 123 (118 passed, 5 xfailed) | 100.0% (39/39) | 100.0% (30/30) | **Тийм** — lab 40.01 / 41 / 50, total 101 |
| AI 2 (Claude Haiku 5.5) | 106 (104 passed, 2 xfailed) | 100.0% (39/39) | 100.0% (30/30) | **Тийм** — lab 41 / 50 |

### Нэмэлт даалгавар 1 — mutmut (`results/mutmut-tests_*.txt`)

`pyproject.toml`-ын `pytest_add_cli_args_test_selection`-г багц бүрээр сольж `mutmut run` + `mutmut results`
ажиллуулсан (нийт 107 мутант; файл эх хувилбартаа буцаасан).

| Багц | Алсан 🎉 | Амьд үлдсэн 🙁 | Mutation score | Амьд мутантууд (функцээр) |
|---|---|---|---|---|
| Pynguin | 47 | 60 | 43.9% | gpa 5, letter_grade 12, scholarship 13, total_score 30 |
| Hypothesis | 57 | 50 | 53.3% | gpa 4, letter_grade 9, scholarship 16, total_score 21 |
| AI 1 | 81 | 26 | 75.7% | gpa 4, letter_grade 1, scholarship 4, total_score 17 |
| AI 2 | 81 | 26 | 75.7% | gpa 4, letter_grade 1, scholarship 4, total_score 17 |

Хамралтын хүснэгттэй **зөрж байна**: Hypothesis ба AI хоёулаа 100/100 хамралттай ч mutation score 53% vs
76%. Hypothesis-ийн шинжүүд «олонлог/монотон» маягийн сул oracle тул scholarship-ийн босгыг (3.8→3.9 г.м.)
өөрчилсөн мутантууд амьд үлдэнэ; AI-гийн зааг утгатай яг хүлээлттэй тестүүд тэднийг алдаг. AI1-ийн амьд 26
мутантын 25 нь зөвхөн алдааны мессежийг өөрчилсөн (`ValueError(None)`, `"XX...XX"`, том/жижиг үсэг) —
спецификаци мессежийг тодорхойлоогүй тул бараг эквивалент мутант; цорын ганц «жинхэнэ» амьд мутант нь
`lab > 50 → lab > 51` (40-50 мужийн тестүүд xfail тул 50/51-ийг ялгадаггүй).

### Дүгнэлт

1. **Pynguin** нь хүний оролцоогүйгээр хурдан (60 сек) өндөр хамралт (97.4% / 96.7%) гаргасан ч assertion нь
   одоогийн зан төлөвийг хуулсан regression oracle тул спецификацийн зөрчлийг олох чадваргүй — нуугдсан алдааг олоогүй.
2. Тиймээс Pynguin хуучин (legacy) кодыг refactor хийхээс өмнө «өөрчлөгдөхгүй байх» сүлжээ (characterization test)
   болгоход хамгийн тохиромжтой, шинэ кодын зөв эсэхийг батлахад биш.
3. **Hypothesis** алдааг олсон, учир нь шинж чанар нь спецификациас ирсэн oracle бөгөөд талбар бүрийн мужаас гадуурх
   утгыг өргөн үүсгэсэн; хумисан жишээ (`lab=41.0`) алдааг шууд оношилно.
4. Гэвч Hypothesis-ийн амжилт стратегиас хамаардаг: зөвхөн хүчинтэй мужид үүсгэсэн `0 ≤ total ≤ 100` шинж ногоон
   байсан, мөн mutation score нь хоёр дахь хамгийн бага (53%) — сул шинжүүд олон мутантыг алдаггүй.
5. **LLM** (хоёр AI) спецификацийг уншиж кодтой тулгаж чадсан тул алдааг хамгийн тодорхой барьж, 100% хамралт,
   хамгийн өндөр mutation score (75.7%) гаргасан; энэ лабд hallucination гараагүй ч AI-гийн гаралтыг ажиллуулж,
   улаан тест бүрийг спекээр шалгах шат заавал хэрэгтэй.
6. **Хамралт өндөр ≠ алдаа олдоно.** Дөрвөн багц бүгд ~97-100% хамралттай ч Pynguin алдааг олоогүй; Лекц 9-ийн
   хамралтын шалгуур (statement/branch) нь «мөр ажилласан эсэх»-ийг л хэмждэг, «үр дүн зөв эсэх»-ийг биш.
7. Лекц 11-ийн mutation testing энэ ялгааг харуулсан: ижил 100% хамралттай Hypothesis ба AI багцууд 57 ба 81
   мутант алсан — тестийн чанарыг oracle-ийн хүч тодорхойлно.
8. `lab > 50` алдаа нь салаа хамралтын «харалган цэг» юм: салааны хоёр тал хоёулаа ажилласан (lab=1593 ба lab=0)
   ч 40-50 хоорондох оролтыг хэн ч шалгаагүй бол хамралт 100% хэвээр байна — зааг утгын шинжилгээ хэрэгтэй.
9. Практикт: тодорхой спецификацитай бизнесийн логик (тооцоолол, тэтгэлэг) → Hypothesis + AI-аар үүсгээд хүн хянах;
   спецификацигүй хуучин систем → Pynguin-оор characterization тест; чухал модулийн тестийн чанарыг mutmut-ээр баталгаажуулах.
10. Гурван арга бие биенээ нөхдөг: Pynguin хамралтыг хямдаар өгнө, Hypothesis санамсаргүй ирмэгийн тохиолдол олно,
    LLM спецификацийн зөрүүг уншина — ганц аргад найдах нь эрсдэлтэй.

---

## Репозиторийн бүтэц

```
calc.py, requirements.txt, pyproject.toml, covpct.py, .gitignore   # starter (calc.py өөрчлөгдөөгүй)
tests_pynguin/test_calc.py        # A
tests_hypothesis/test_properties.py  # B
tests_ai1/test_calc.py, tests_ai2/test_calc.py  # C
prompts/ai1.md, prompts/ai2.md
results/                          # бүх ажиллуулалтын текст гаралт + хамралтын JSON
```
