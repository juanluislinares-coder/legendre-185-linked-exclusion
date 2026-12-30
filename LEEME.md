# Los pares de Legendre enlazados de largo 145 y 185 no admiten multiplicador no trivial, con una exclusión exhaustiva en 185 para {1, 26, 121}

Juan Luis Linares O. (ORCID https://orcid.org/0009-0007-6510-8409) · 29 de diciembre de 2026, versión 2 del 30 de diciembre de 2026 · S1N

## Resumen

Un par de Legendre de largo impar n son dos listas a, b de ±1, cada una de suma 1, con PAF_a(s) + PAF_b(s) = −2 para todo s ≠ 0. El largo 185 es uno de los ocho menores que 200 para los que no se conoce ningún par. Informamos un cálculo completo hecho dentro de S1N, el proyecto de una inteligencia artificial de optimización creada por el autor: **no existe par de Legendre de largo 185 en que a quede fija por el grupo de multiplicadores H = {1, 26, 121} y b sea a leída de u en u, con u una raíz cuadrada de −1 módulo 185.** Dos compresiones redujeron el espacio a 5.940 casos y 249.396.565.830 listas, todas revisadas. Es una exclusión parcial: no decide si existe un par de Legendre de largo 185. No hallamos publicación anterior de este resultado; ver la sección 6.

**Versión 2 (30 de diciembre de 2026).** Agregamos el Teorema A: en un par de Legendre enlazado de largo 145 o 185, la primera fila no queda fija por ningún multiplicador h ≠ 1, ni siquiera salvo traslación. Todo caso salvo {1, 26, 121} en 185 se prueba a mano; una parte ya se conocía (sección 9.5). Agregamos también el Teorema B: ningún par de Legendre de largo 185, enlazado o no, tiene sus dos comprimidas a largo 37 simétricas. Ver la sección 9.

## 1. Introducción

Los pares de Legendre dan matrices de Hadamard de orden 2n + 2 con dos núcleos circulantes [1, 2]. Los largos abiertos bajo 200 se listaron en [4]; 169 y 195 se resolvieron en [5], y 195 de nuevo, de forma independiente, en [9] y [6]. Quedan ocho: 115, 145, 159, 161, 175, 177, 185 y 187.

Los pares de largo 169 y 205 de [5] tienen una forma especial: la primera lista queda fija por un grupo de multiplicadores y la segunda es la primera leída con una raíz cuadrada de −1. Las conclusiones de [5] preguntan para qué otros largos y grupos la compresión permite una clasificación completa. El censo de [6] descarta 135 grupos de multiplicadores en los largos abiertos, y en 185 deja sin decidir el grupo {1, 26, 121}.

Nuestra contribución: para el largo 185 y ese grupo, la forma usada en [5] se revisa entera y no da ningún par.

## 2. Definiciones

Los índices viven en Z/185Z. PAF_x(s) = Σ_i x_i x_{i+s}.

(1) Par de Legendre: Σ a_i = Σ b_i = 1 y PAF_a(s) + PAF_b(s) = −2 para s ≠ 0. Fuente: [1].

(2) a queda fija por H = {1, 26, 121} si a_i = a_{26 i} para todo i, sin traslación. H es el subgrupo de orden 3 generado por 26.

(3) b es la decimación de a por u si b_i = a_{u i}. Entonces PAF_b(s) = PAF_a(u s). Fuente: [5, sección 2].

(4) Las raíces cuadradas de −1 módulo 185 son ±43 y ±68. Leer con −u da la lista de u al revés, con la misma PAF; por eso u = 43 y u = 68 cubren las cuatro.

Trabajamos con la normalización Σ a_i = 1; la condición (5) de abajo obliga por sí sola a que la suma sea ±1 y no cambia al invertir todos los signos. Con (1) y (3), un *par enlazado* —un par de Legendre (a, b) en que b es la decimación de a por una raíz cuadrada u de −1— es una sola lista a de suma 1 con

(5) PAF_a(s) + PAF_a(u s) = −2 para todo s ≠ 0. Fuente: este trabajo, a partir de (1) y (3).

## 3. Teorema

**Teorema (por cálculo).** Ninguna lista a de ±1 y largo 185 cumple (2) y (5), ni con u = 43 ni con u = 68. Dicho de otro modo: ningún par de Legendre (a, b) de largo 185 tiene a fija por {1, 26, 121} y b igual a la decimación de a por una raíz cuadrada de −1.

La demostración es un cálculo completo, descrito en las secciones 4 y 5. No está formalizada en un asistente de pruebas.

**Observación.** El teorema cubre también a fija por H salvo traslación, y b cualquier traslado de la decimación. Si a_{26 i + c} = a_i para todo i, entonces a no cambia al trasladarla en 703c (tres aplicaciones; 703 = 1 + 26 + 26²). Si 5 no divide a c, eso da período 37 y Σ a_i sería múltiplo de 5. Luego 5 divide a c, y el traslado a_{i+k} con 25k ≡ −c (mód 185) cumple (2). Trasladar b no cambia PAF_b. Fuente: este trabajo.

## 4. Reducción

**Compresión.** Para d divisor de 185 sea C_r = Σ_{i ≡ r (mód d)} a_i, una lista de largo d. Para una lista que cumple (5):

(6) Σ_r C_r = 1.
(7) Σ_r C_r² = 185 − 185/d + 1, es decir 149 para d = 5 y 181 para d = 37.
(8) PAF_C(s) + PAF_C(u s) = −2·185/d para s ≢ 0 (mód d), es decir −74 para d = 5 y −10 para d = 37.

Fuente: (6) es la normalización. (7) y (8) salen de [3, teorema 3, ecuación (19)] con m = 185/d, α_0 = 370 y α = −2, aplicado al par (a, b) de (5).

**Estructura.** Como 26 ≡ 1 (mód 5), H lleva cada clase de restos módulo 5 en sí misma. Módulo 37 el 26 tiene orden 3, y los 36 restos no nulos forman 12 órbitas. Los 185 índices son los 5 múltiplos de 37, fijos por H, y 60 órbitas de tamaño 3. Una lista que cumple (2) es entonces una rejilla de 5 × 12 signos (fila = resto módulo 5, columna = órbita módulo 37) más 5 signos f_0, …, f_4 en los puntos fijos. Fuente: este trabajo.

**Consecuencias.** La fila j de la rejilla da C_j = f_j + 3·(suma de sus 12 signos), así que C_j ≡ f_j (mód 6): la compresión a 5 fija los cinco f_j y cuántos signos + lleva cada fila. La compresión a 37 fija cuántos signos + lleva cada columna, y su entrada en 0 vale Σ f_j. Fuente: este trabajo.

**Candidatas.** Las condiciones (6)–(8), junto con C_j ≡ ±1 (mód 6) en el largo 5 y la estructura de órbitas que impone (2) en el largo 37, dejan 120 listas comprimidas de largo 5 (las permutaciones de −7, −5, 1, 5, 7) y 3.468 de largo 37, las mismas para u = 43 y u = 68, porque 43 ≡ 68 (mód 5) y 43 ≡ −68 (mód 37).

**Equivalencia.** Si a cumple (2) y (5), también las cumple i ↦ a_{t i} para toda unidad t, porque multiplicar conmuta. Por el teorema chino del resto, t se puede elegir con cualquier par de restos no nulos módulo 5 y módulo 37; así las dos compresiones se normalizan por separado. Quedan 30 clases de largo 5 y 293 de largo 37, es decir 8.790 combinaciones. Toda clase de largo 5 tiene Σ f_j = 1, y 198 de las 293 clases de largo 37 tienen un 1 en la entrada 0, lo que da 30 × 198 = 5.940 casos. Fijar las dos compresiones y recorrer después las rejillas binarias con esos márgenes adapta el método de [8]. Fuente: este trabajo.

## 5. Recorrido completo

Para cada uno de los 5.940 casos, el programa `agota.c` recorre todas las rejillas de 5 × 12 con las cuentas pedidas por fila y por columna, columna por columna. En cada rejilla prueba (5) en s = 1 para los dos valores de u y, si se cumple, en todos los s.

| Cantidad | Valor |
|---|---|
| Casos | 5.940 |
| Rejillas recorridas | 249.396.565.830 |
| Pruebas que pasan s = 1 (rejilla y u) | 47.538.672.463 |
| Listas que cumplen (5) | 0 |
| Tiempo | unos 65 minutos con 8 procesos en un Apple M5 Pro; menos de 16 MB de memoria entre los ocho recorridos en C |

**Comprobaciones.**

1. El número de rejillas de cada caso se calculó aparte por programación dinámica (`casos_185.py`). El recorrido visitó exactamente ese número en cada uno de los 5.940 casos.
2. Los mismos programas en el largo 65 (grupo generado por 16, compresiones 5 y 13) hallan 20 clases para u = 8 y 5 clases para u = 18. La fuerza bruta sobre las 2^25 listas fijas por el grupo da las mismas 20 clases para u = 8 (`control_65.py`, que se corre sólo con la salida de u = 8; `control_65_dos.py` toma la salida de los dos).
3. El generador de candidatas reproduce la compresión a 13 del par publicado de largo 169 [5] (esta comprobación no viene en el paquete).
4. Una lectura independiente de GPT (OpenAI Codex) recalculó las 120 y 3.468 candidatas, las 293 clases, los 5.940 casos y el total de rejillas, repitió dos casos enteros por otro método y predijo los valores 20 y 5 de la comprobación 2 antes de que se corrieran. No repitió la corrida completa.

No hay control positivo en el propio largo 185, porque no se conoce ningún par de Legendre de ese largo.

## 6. Alcance y trabajos anteriores

El teorema descarta sólo los pares enlazados. No dice nada de pares de largo 185 con las dos listas fijas por {1, 26, 121} pero no enlazadas, con otro grupo de multiplicadores o sin ninguno.

El 29 de diciembre de 2026 buscamos por fecha en Zenodo (56 fichas), GitHub (27 repositorios), arXiv y OpenAlex, y leímos enteros [5] y el trabajo posterior [7]. Ninguno trata este caso. No buscamos dentro del código de GitHub ni en catálogos de pago. No sabemos si el resultado es original.

## 7. Archivos

| Archivo | Contenido |
|---|---|
| README.md | Esta nota en inglés |
| code/comprimidas.py | Candidatas comprimidas a partir de (6)–(8) |
| code/casos.py, code/casos_185.py | Los casos y el número exacto de rejillas de cada uno |
| code/agota.c | El recorrido completo |
| code/revisa_agota.py | Compara la corrida con las cuentas exactas |
| code/control_65.py, code/control_65_dos.py | Controles en el largo 65 |
| code/corre_agota_185.zsh | El guion usado en la corrida (8 procesos, se puede retomar) |
| data/casos_185.txt | Los 5.940 casos |
| data/agota_185/parte_0.txt … parte_7.txt | Salida de la corrida: una línea por caso |
| LICENSE.txt | Licencias |
| SHA256SUMS.txt | Huellas de los archivos |

Los comentarios de los programas están en español.

## 8. Cómo repetirlo

Requiere Python 3 con NumPy y un compilador de C (GCC o Clang). Usar un archivo de salida nuevo: el recorrido agrega y se salta los casos ya escritos. Las dos primeras órdenes arman el programa y los 5.940 casos; la tercera es la corrida completa, entre 5 y 9 horas en un núcleo; la cuarta la compara con las cuentas exactas; la última revisa la corrida guardada.

    cc -O3 -o agota code/agota.c
    python3 code/casos.py 185 26 43 5 37 > casos.txt
    CASOS=casos.txt SALIDA=out.txt ./agota 185 26 5 37 43 68
    python3 code/revisa_agota.py casos.txt out.txt
    python3 code/revisa_agota.py data/casos_185.txt data/agota_185/parte_*.txt

El control en el largo 65:

    python3 code/casos.py 65 16 8 5 13 > c65.txt
    CASOS=c65.txt SALIDA=o65_8.txt ./agota 65 16 5 13 8
    python3 code/control_65.py o65_8.txt
    CASOS=c65.txt SALIDA=o65_both.txt ./agota 65 16 5 13 8 18
    python3 code/control_65_dos.py o65_both.txt

## 9. Versión 2: sin multiplicador en los largos 145 y 185

Agregada el 30 de diciembre de 2026. Los índices están en Z/lZ; un par enlazado es un par de Legendre con b_i = a_{u i}, u² ≡ −1 (mód l).

**Teorema A.** Sea l = 145 o 185 y (a, b) un par de Legendre enlazado de largo l. No hay unidad h ≢ 1 (mód l) ni c con a_{h i + c} = a_i para todo i.

**Teorema B.** Ningún par de Legendre de largo 185, enlazado o no, tiene simétricas sus dos comprimidas a largo 37 (para cada fila, C_{c−r} = C_r para algún c). En particular, ninguno tiene las dos filas fijas, salvo traslación, por multiplicadores ≡ −1 (mód 37), como 36 o 184.

Ninguno de los dos teoremas decide si existe un par de Legendre de largo 145 o 185.

### 9.1 Traslaciones y orden primo

Lema 0. Sea t = Σ i·a_i. Si a_{h i + c} = a_i para todo i, como Σ a_i = 1 resulta c ≡ (1 − h)t. Así, a desplazada en t queda fija por h sin traslación, y b desplazada en u⁻¹t mantiene el enlace. Una potencia de una afinidad es afinidad, así que basta tratar los subgrupos de orden primo.

| Largo | Subgrupo de orden primo | Prueba | Ya cubierto por |
|---|---|---|---|
| 145 | {1, 59}, {1, 144} (≡ −1 mód 5) | 9.2 | — |
| 145 | {1, 86} (≡ −1 mód 29) | 9.4 | — |
| 145 | ⟨16⟩, orden 7 | 9.3 | censo de [6], por tipo |
| 185 | {1, 149} (≡ −1 mód 5) | 9.2 | [10, Corolario 3.2] con q = 31 |
| 185 | {1, 184} | 9.2 y Teorema B | [10, Corolario 3.2] |
| 185 | {1, 36} (≡ −1 mód 37) | Teorema B | — |
| 185 | {1, 26, 121} | Secciones 3–5 (recorrido completo) | — |

### 9.2 Compresión a largo 5

En un par enlazado la comprimida de b es una permutación de la de a, así que cada una tiene Σ C_r² = l − m + 1, con m = l/5. Si h ≡ −1 (mód 5), C = (C0, C1, C2, C2, C1). Con S = C1 + C2 y D = C1 − C2 (ambos pares) sale (5S − 2)² + 5D² = 20m + 4, o sea x² + 5y² = 5m + 1. Eso da 146 para l = 145 y 186 para l = 185. Los dos son ≡ 2 (mód 8), y x² + 5y² sólo toma los valores 0, 1, 4, 5 y 6 módulo 8.

### 9.3 Largo 145 y el grupo de orden 7 (hallado por GPT)

Cada clase de restos módulo 5 tiene un punto fijo y cuatro órbitas de 7, así que C_j ≡ ±1 (mód 14). Como Σ C_j² = 117 < 13², todo C_j valdría ±1, y entonces la suma sería 5. La misma cota excluye pares no enlazados con las dos filas fijas (10 ≠ 234). Un recorrido completo (code/directo.c, 2^25 filas) coincide.

### 9.4 Largo 145 y {1, 86} (hallado por GPT)

Sea α el coeficiente de Fourier de la comprimida a 29 en un carácter primitivo, σ la acción de u = 12 y X = α + iσ(α) en K = Q(ζ29)⁺(i). Entonces X·X̄ = 292 = 4·73. τ = Frob₇₃⁷ actúa como σ (73⁷ ≡ −12 mód 29) y fija i (73 ≡ 1 mód 4), así que τX = iX̄. Como τ fija cada primo sobre 73, v(X) = v(X̄), y v(292) sería par. Es 1. Esta prueba necesita el enlace. Una cuenta completa (code/simetrica.c) también da 0.

### 9.5 Prueba del Teorema B y trabajos anteriores

Tras recentrar, cada fila tiene coeficiente real: α, β ∈ Q(ζ37)⁺ y α² + β² = 372. Los primos sobre 3 tienen grado de residuo 9. Como 3⁹ ≡ 3 (mód 4), −1 no es cuadrado en F_{3⁹}, así que v₃(α² + β²) es par. Pero v₃(372) = 1. Es [10, Lema 3.1] con grado de residuo impar en vez de 1; o, lo que es lo mismo, la condición de autoconjugación de Turyn [11], porque 3⁹ ≡ −1 (mód 148). El método es conocido; no hallamos su aplicación al largo 185.

Trabajos anteriores. [10, Corolario 3.2] ya excluye, para todo par con un grupo de multiplicadores común cuya imagen módulo 5 sea {±1}, las clases {1, 149} y {1, 184} de largo 185. El censo de [6] elimina, por tipo (orden 7, 25 órbitas), el grupo de orden 7 de largo 145; no leímos el código del censo. La restricción por órbitas de 9.3 se parece a [12]. El 30 de diciembre de 2026 buscamos en Zenodo (71 fichas), GitHub (28 repositorios) y arXiv (15 artículos) por fecha. Lo nuevo, hasta donde hallamos, es 9.2 en largo 145, 9.4, el Teorema B para {1, 36} y las secciones 3–5.

### 9.6 Controles, archivos y órdenes

simetrica da 2 en los largos primos 13, 29 y 37, donde el par de restos cuadráticos es simétrico. directo da 2 y 234 en largo 13, y 6 en largo 29 (h = 7). La regla del Teorema B no prohíbe ninguno de 308 largos primos p ≡ 1 (mód 4), donde hay pares simétricos; esto muestra coherencia, no es prueba.

| Archivo | Contenido |
|---|---|
| code/simetrica.c | Cuenta todas las comprimidas simétricas de un par enlazado |
| code/directo.c | Cuenta todas las filas fijas por un grupo |
| data/v2/salida_simetrica_185_37.txt | 185 a largo 37: 0 (1.089 s de procesador, 1,4 MB) |
| data/v2/salida_directo_145_orden7.txt | Controles y 145 con ⟨16⟩: 0 |
| data/v2/salida_aritmetica_185_145.txt | La aritmética de 9.2 y 9.5 |

    cc -O2 -o simetrica code/simetrica.c
    ./simetrica 13 13 5; ./simetrica 29 29 12; ./simetrica 37 37 6
    ./simetrica 145 29 12
    ./simetrica 185 37 43
    cc -O2 -o directo code/directo.c
    ./directo 13 12 5; ./directo 29 7 12
    ./directo 145 16 12 17

## 10. Agradecimientos y uso de IA

Juan Luis Linares O. dirigió el trabajo dentro de S1N, el proyecto de una inteligencia artificial de optimización creada por el autor. Los programas de este paquete son C y Python sueltos; Claude (Anthropic) los escribió, y esta nota, bajo su dirección. GPT (OpenAI Codex) hizo la lectura independiente de la sección 5 y arbitró la nota; otra sesión de Claude la arbitró de nuevo con programas propios. El método sigue a [5]; el censo de [6] mostró que este grupo estaba sin decidir. En la versión 2, GPT halló las pruebas de 9.3 y 9.4 y leyó el resto, y otra sesión de Claude la arbitró; sus correcciones están aplicadas.

## Referencias

[1] R. J. Fletcher, M. Gysin y J. Seberry, Application of the discrete Fourier transform to the search for generalised Legendre pairs and Hadamard matrices, Australas. J. Combin. 23 (2001), 75–86.
[2] I. S. Kotsireas, C. Koukouvinos y J. Seberry, Hadamard ideals and Hadamard matrices with two circulant cores, European J. Combin. 27 (2006), 658–668. doi:10.1016/j.ejc.2005.03.004.
[3] D. Ž. Đoković e I. S. Kotsireas, Compression of periodic complementary sequences and applications, Des. Codes Cryptogr. 74 (2015), 365–377. doi:10.1007/s10623-013-9862-z.
[4] I. S. Kotsireas, C. Koutschan, D. A. Bulutoglu, D. M. Arquette, J. S. Turner y K. J. Ryan, Legendre pairs of lengths ℓ ≡ 0 (mod 5), Spec. Matrices 11 (2023), 20230105. doi:10.1515/spma-2023-0105; arXiv:2111.02105v3.
[5] B. Blackthorn, Legendre pairs of lengths 169, 195 and 205, Zenodo, 9 de octubre de 2026. doi:10.5281/zenodo.23272644 (versión 1.0.1).
[6] M. Van Horn, A binary Legendre pair of length 195: preprint, witness, exact verifier, and zero-dependency Lean 4 formalization, Zenodo, 9 de diciembre de 2026. doi:10.5281/zenodo.25015151 (versión 3.0.0).
[7] B. Blackthorn, Conductor descent and exact exclusions for Legendre pairs, Zenodo, 17 de diciembre de 2026. doi:10.5281/zenodo.25343839 (versión 1.0.0).
[8] J. S. Turner, I. S. Kotsireas, D. A. Bulutoglu y A. J. Geyer, A Legendre pair of length 77 using complementary binary matrices with fixed marginals, Des. Codes Cryptogr. 89 (2021), 1321–1333. doi:10.1007/s10623-021-00862-y.
[9] M. D. Stapleton, Resolution of open Legendre pair length l = 195 and two-circulant-core Hadamard matrix H_392 via pure-omega orbit-space tabu search and zero-choice Lean 4.36.0, Zenodo, 4 de diciembre de 2026. doi:10.5281/zenodo.24803808.
[10] Z. Liu, A density-one obstruction to quadratic-residue multipliers of Legendre pairs, Zenodo, 2026. doi:10.5281/zenodo.22650585; later record doi:10.5281/zenodo.23269526.
[11] R. J. Turyn, Character sums and difference sets, Pacific J. Math. 15 (1965), 319–346.
[12] A. F. Ramos, D. B. Hulak and R. J. G. B. de Queiroz, Multiplier obstructions for Legendre pairs of length 333, arXiv:2607.20765v2 (2026).

Licencia: CC BY 4.0 para el texto; MIT para los programas.
