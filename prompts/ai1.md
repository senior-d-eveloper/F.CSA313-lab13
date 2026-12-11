# AI 1 — Claude Sonnet 5.5 (Anthropic, загвар: claude-sonnet-5-5)

- **Огноо:** 2026-12-11
- **Орчин:** Claude Code доторх шинэ, контекстгүй агент (өмнөх яриа, бусад тест файлыг харахгүй). Агентад зөвхөн `calc.py` (спецификацитай docstring) уншуулсан.
- **Гаралт:** `tests_ai1/test_calc.py` — AI бичсэн файлыг шууд хуулсан; дараа нь зөвхөн `@pytest.mark.xfail(strict=True)` тэмдэглэгээ нэмсэн (README-ийн засварын хүснэгтийг үз).

## Prompt 1 (эхний)

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

Модуль: /tmp/.../scratchpad/ai1/calc.py (зөвхөн энэ файлыг уншина уу, өөр файл бүү унш).
Тестээ /tmp/.../scratchpad/ai1/test_calc.py файлд бич (`import calc` гэж импортлоно). Тестээ ажиллуулах шаардлагагүй — зөвхөн бичээд, эцэст нь хэдэн тест бичсэнээ товч хэлнэ үү.
```

## Prompt 2 (хэмжүүрээр давталт — coverage-ийн Missing баганыг өгсөн)

```
Давталт: таны тестүүдийг ажиллуулахад 70 passed, 4 failed (test_total_score_out_of_range_raises[args3,args4,args5] ба test_total_score_never_exceeds_100_even_with_lab_overflow — бүгд "DID NOT RAISE ValueError"). pytest-cov term-missing:
Name      Stmts   Miss Branch BrPart  Cover   Missing
calc.py      39      0     30      0   100%
Missing багана хоосон — мөр/салааны хамралт бүрэн. Хамралтад харагддаггүй зай дээр нэмэлт тест бич: (1) letter_grade/gpa-гийн хөвөгч таслалын зааг (89.999…, 59.999…), (2) scholarship-ийн gpa=0, gpa=4, credits=0 зааг, (3) total_score-ийн талбар бүрийн яг 0 ба яг дээд зааг (хүчинтэй), float оролт. Шинэ тестүүдээ test_calc.py файлын ТӨГСГӨЛД нэм (байгааг бүү өөрчил). Ажиллуулах шаардлагагүй; хэдэн тест нэмснээ товч хэл.
```
