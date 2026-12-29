# A unified criterion for book Ramsey numbers and 36 new values

Juan Luis Linares O. · ORCID 0009-0007-6510-8409 · work done with S1N · 29 December 2026

If two sequences of length a+b, built from sets A = -A and B with |B| = a, have nonpositive total autocorrelation at every
nonzero shift, then 2(a+b)+1 <= R(B_a, B_b) <= 2(a+b)+2. For b-a <= 4, under explicit conditions on b, the value is 2(a+b)+1.
With S1N, an artificial intelligence system for optimization created by the author, we found such sequences for 65 pairs.

Version 2 adds definitions, a comparison of the 36 new values with the known infinite families, four complete ranges (among
them R(B_{n-1}, B_n) = 4n-1 for 2 <= n <= 75), search records, a comparison with other methods, and the 36 solutions in print.
Theorem 1, the 65 values, the solutions and the Lean file are unchanged from version 1.

| File | Content |
|---|---|
| article.pdf, article_es.pdf (and .tex) | the article, in English and Spanish |
| UnifiedCriterion.lean | Theorem 1 for all a <= b, and the 65 values |
| witnesses/ | the 65 solutions (sets A and B) |
| ANNEX.txt, ANEXO.txt | the 36 new cases one by one, in English and Spanish: sets, page counts, margins and source of the upper bound |
| verify_annex.py | checks ANNEX.txt from its text alone, edge by edge |
| verify.py, verificar.s1n | independent checks of every edge and of condition (3) (Python; S1N-PROG) |

## Check

    shasum -a 256 -c SHA256SUMS.txt
    python3 verify.py
    python3 verify_annex.py ANNEX.txt

Lean 4.29.1 with Mathlib revision 5e932f97dd25: `lake env lean UnifiedCriterion.lean`.

## Credits

The two-block criterion is due to D. Ardila and A. Henriksson, and for b-a = 2 its two-sequence form is in Ardila. The upper
bounds are due to C. C. Rousseau and J. Sheehan, T. D. Parsons, L. Dai and Q. Lin, and D. Ardila. Of the 65 values, 29
were published before by latenights054 (20 December 2026, doi:10.5281/zenodo.25462864), 14 of them first by 9vhwud-max
(17 December 2026), and are not claimed here. The other 36 were announced in the author's earlier deposits; we found no
earlier publication of them. See the article for all sources.
The S1N search code is not included. AI assistance came from Claude, OpenAI Codex and Gemini. License: CC BY 4.0.
