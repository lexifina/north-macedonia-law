# Амандмани на Уставот

The texts of Amendments I to XXXVI to the Constitution, as separately published (the articles in `ustav/` show the Constitution with each amendment applied, dated on its in-force day; these files hold the amendments themselves, including their closing points naming the article each one supplements or replaces). One file per amendment: `amandman-01.md` (Амандман I) to `amandman-36.md` (Амандман XXXVI).

| Amendments | Adopted and in force | Source |
| --- | --- | --- |
| I, II | 6 January 1992 | Собрание |
| III | 1 July 1998 | Собрание |
| IV-XVIII | 16 November 2001 | Собрание |
| XIX | 26 December 2003 | Собрание |
| XX-XXX | 7 December 2005 | Собрание |
| XXXI | 9 January 2009 | Собрание |
| XXXII | 12 April 2011 | Собрание |
| XXXIII-XXXVI | adopted 11 January 2019, in force 12 February 2019 (Службен весник на Република Македонија бр. 6/19) | Уставен суд |

Sources: Собрание (the Assembly), "Устав на Република Македонија со амандманите", <https://www.sobranie.mk/WBStorage/Files/UstavnaRmizmeni.pdf> (sha256 `8b14b8efa8a8e307255eb06c9336478435d2292ce9ff4dbe70614236dc3d0c77`), pages 24-36, which print each promulgation decision and the amendments as adopted (up to XXXII); Уставен суд (the Constitutional Court), consolidated edition printing every amendment beside the provision it changes, <https://ustavensud.mk/wp-content/uploads/2024/09/Устав-на-Република-Северна-Македонија.pdf> (sha256 `6c8c58c8887a87f1cb8441a1019d3fb3fc8235346feaa7fcfeac51240fb835d2`), for XXXIII-XXXVI. Both retrieved 2026-12-10; the text is taken from the PDFs' text layers.

Editing: words printed letter-spaced are closed up, soft hyphens removed, and one Latin "a" inside a Cyrillic word (Амандман XXXIV, "кaко") written as Cyrillic "а"; spelling is otherwise as printed (e.g. "проласување" in the Assembly's print).

Check: every paragraph written occurs in its source text (135/135); the Assembly's pages were also read with Macedonian OCR, which agrees with the text layer on 4,201 of its 4,586 words (the rest are OCR misreadings, chiefly Roman numerals). Reproduce: `python -X utf8 tools/constitution/amandmani.py --write`.
