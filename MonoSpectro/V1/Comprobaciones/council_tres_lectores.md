# llm-council — prueba de los tres lectores (MonoSpectro V1 corregida)

Tipo de consejo: un solo modelo, una conversación, tres posturas mantenidas por separado. Comparten los puntos ciegos del modelo: su acuerdo pesa menos que el de modelos distintos. Lectura interna del proyecto, no revisión externa.

Pregunta común: con el título, el resumen, la Fig. 1, el final de la introducción y el resto del texto corregido, ¿pasa el artículo a revisión, se entiende fuera del campo y qué objeciones quedan?

## Asiento A — editor con 2 minutos (busca qué falla)
Título genérico («Portable Spectrophotometry Using a Monochrome Camera»): suena a otro instrumento barato más. El resumen lo rescata: la primera frase plantea el problema (la concordancia en muestras no usadas se muestra poco), da la cifra con su punto de partida (0,32 → 0,07) y el hallazgo que sorprende (las correcciones de 6 o más coeficientes son peores; la de 722 coeficientes es la peor). El final de la introducción dice exactamente qué se muestra. La Fig. 1 es un esquema óptico limpio, aunque no muestra la idea de la corrección; el resumen gráfico sí enseña los espectros. Lo mandaría a revisión. Riesgo: un editor con prisa no ve el hallazgo en el título. Confianza 0,7.

## Asiento B — científico de otro campo (busca que se entienda)
Se entiende: una cámara barata con una red de difracción mide absorbancia, se queda corta en la escala y tres números la corrigen; probado con colorantes que no se usaron para ajustar. El argumento físico (la razón I0/I cancela la respuesta del sensor, así que solo lo que rompe la proporcionalidad cambia la escala) es claro y transferible. Le falta: por qué no basta con leer la salida RAW. Ahora se responde en el último párrafo de la Discusión, pero llega tarde. «Calibration transfer» se explica en una frase. Confianza 0,75.

## Asiento C — árbitro escéptico (busca exageraciones)
1. Tres colorantes de validación: el ranking entre modelos de 1–4 coeficientes ya no se afirma más allá de lo que da la tabla (corregido: «differences small compared with the spread between dyes», CR mejor sin A²). Bien.
2. El término A² se añadió tras ver la validación: declarado, con el resultado sin él en la Tabla II. Bien.
3. Eje de longitud de onda: se usó Hg pero no se da exactitud (residuo en nm); RC desplazado −13 nm. Seguiré pidiéndolo.
4. Por qué no RAW: ahora el texto lo dice; pediré cuánto queda de corrección con RAW. Sin datos, objeción menor.
5. Sin incertidumbre de los coeficientes ni del RMSE (bootstrap); sin muestra real; una sola unidad. Pediré al menos el intervalo de g0, g1, h o una prueba de estabilidad entre días.
6. Datos espectrales no publicados: lo pediré.
Veredicto probable: revisión menor a mayor acotada. Confianza 0,65.

## Juez (anónimo A, B, C)
- **Acuerdos:** el resumen y el final de la introducción cuentan ahora el problema, la estrategia y el hallazgo; las afirmaciones están dentro de la evidencia; las declaraciones están en su sitio.
- **Desacuerdo:** A y B consideran que el relato pasa; C cree que la falta de exactitud de longitud de onda, de incertidumbre de coeficientes y de datos abiertos dará una ronda. Argumento más fuerte de C: los árbitros de IEEE Sensors piden caracterización completa del sensor.
- **Comprobado con herramienta:** cifras de la Tabla II y del texto (check_numbers.py, exit 0, control con fallo plantado); 24 referencias existen (verify_bibtex); compilación sin errores.
- **No verificable aquí:** contenido de [Workman 2018] y de la propia revisión (arXiv 2610.09180) para «expansiones polinómicas»; estadístico de «2,1 veces / 4,9 veces».
- **Respuesta final:** se manda a revisión; estimación revisión menor si el autor añade la exactitud de longitud de onda (P1) y algún intervalo de los coeficientes (P3); mayor acotada si no. Confianza 0,65.

| Asiento | Posición | Confianza |
|---|---|---|
| A editor | a revisión; título débil | 0,7 |
| B otro campo | se entiende; RAW llega tarde | 0,75 |
| C árbitro | menor–mayor acotada | 0,65 |

Pendiente de una persona: título (Alex lo mantuvo), P1–P3 del autor.
