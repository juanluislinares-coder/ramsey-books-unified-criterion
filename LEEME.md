# Un criterio unificado para números de Ramsey de libros y 36 valores nuevos

Juan Luis Linares O. · ORCID 0009-0007-6510-8409 · trabajo hecho con S1N · 29 de diciembre de 2026

Si dos palabras de largo a+b, formadas con conjuntos A = -A y B con |B| = a, tienen autocorrelación total no positiva en todo
giro no nulo, entonces 2(a+b)+1 <= R(B_a, B_b) <= 2(a+b)+2. Para b-a <= 4, con condiciones explícitas sobre b, el valor es
2(a+b)+1. Con S1N, una inteligencia artificial de optimización creada por el autor, hallamos esas palabras para 65 parejas.

La versión 2 agrega las definiciones, la comparación de los 36 valores nuevos con las familias infinitas conocidas, cuatro tramos
completos (entre ellos R(B_{n-1}, B_n) = 4n-1 para 2 <= n <= 75), los registros de búsqueda, una comparación con otros métodos y
las 36 soluciones impresas. El teorema 1, los 65 valores, las soluciones y el archivo de Lean son los mismos de la versión 1.

| Archivo | Contenido |
|---|---|
| article_es.pdf, article.pdf (y .tex) | el artículo, en español y en inglés |
| UnifiedCriterion.lean | el teorema 1 para todo a <= b, y los 65 valores |
| witnesses/ | las 65 soluciones (conjuntos A y B) |
| ANEXO.txt, ANNEX.txt | los 36 casos nuevos uno por uno, en español y en inglés: conjuntos, conteo de páginas, márgenes y fuente de la cota superior |
| verify_annex.py | comprueba ANEXO.txt sólo con su texto, arista por arista |
| verify.py, verificar.s1n | comprobaciones independientes de cada arista y de la condición (3) (Python; S1N-PROG) |

## Comprobar

    shasum -a 256 -c SHA256SUMS.txt
    python3 verify.py
    python3 verify_annex.py ANEXO.txt

Lean 4.29.1 con Mathlib, revisión 5e932f97dd25: `lake env lean UnifiedCriterion.lean`.

## Créditos

El criterio de los dos bloques es de D. Ardila y A. Henriksson, y para b-a = 2 su forma con dos palabras está en Ardila. Las
cotas superiores son de C. C. Rousseau y J. Sheehan, T. D. Parsons, L. Dai y Q. Lin, y D. Ardila. De los 65 valores, 29 los
publicó antes latenights054 (20 de diciembre de 2026, doi:10.5281/zenodo.25462864), 14 de ellos primero 9vhwud-max (17 de
diciembre), y no se reclaman aquí. Los otros 36 se dieron a conocer en depósitos anteriores del autor; no hallamos
publicación anterior. Todas las fuentes están en el artículo.
El código de búsqueda de S1N no se incluye. Se usó ayuda de Claude, OpenAI Codex y Gemini. Licencia: CC BY 4.0.
