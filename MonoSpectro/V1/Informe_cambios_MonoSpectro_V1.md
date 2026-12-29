# Informe de cambios — MonoSpectro V1 (modo parcial)

**Manuscrito:** *Portable Spectrophotometry Using a Monochrome Camera* (SpecToGo), IEEE Sensors Letters. LaTeX EN + traducción ES.
**Recibido:** 2026-12-08, `153776ed-Archive.zip` (SHA-256 en `SHA256_MonoSpectro_V1.txt`). Primera revisión tras el reinicio que pediste hoy (V1 desde cero).
**Revisión:** lectura interna con Claude en este proyecto; no es una revisión externa.

## 1. Resumen ejecutivo
El trabajo es sólido y honesto: validación con química distinta de la de calibración, una escalera de correcciones de 0 a 722 coeficientes y la declaración de que el término A² se añadió tras ver la validación. Lo que más pesaba en contra era cómo estaba contado (título y resumen de «otro instrumento barato», el hallazgo de que más coeficientes transfieren peor escondido en una frase), una afirmación de ranking que tres colorantes no sostienen («Eq. 2 es la mejor de todas») y la pregunta obvia de por qué no leer la salida RAW. He reescrito resumen, introducción, el orden de las secciones (Muestras y medidas antes de la corrección), los resultados y el cierre; he rebajado el ranking a lo que da la tabla; he enmarcado la corrección para cámaras de salida procesada (decisión tuya); he añadido 7 referencias verificadas (de 10 que comprobé), la declaración de IA y abreviado las revistas al estilo IEEE. Todas las cifras se mantienen y se comprobaron con código.
**Cómo lo vería ahora un árbitro:** revisión menor si añades la exactitud del eje de longitud de onda (P1) y la incertidumbre de los coeficientes (P3); mayor acotada si no. Con la plantilla provisional IEEEtran el PDF ocupa 4 páginas y unas 7 referencias en la 5.ª (lo resuelves tú, como dijiste); con la clase real `IEEE_lsens` (9 pt) probablemente cabe, POR CONFIRMAR.

## 2. Cambios aplicados

### Ciencia y encuadre
| Ubicación | Antes | Después | Motivo |
|---|---|---|---|
| Resultados ¶2 | «Eq. 2 gives the lowest error and the highest R² of all corrections; every correction with more coefficients does worse» | «Corrections with few coefficients transfer better than those with many… Eq. 2 gives the lowest error… The differences among them are small, however, compared with the spread between dyes, and on Congo red the linear term alone does better (0.096 against 0.108). Corrections with six or more coefficients do worse…» | Con 3 colorantes, 0,072 frente a 0,081/0,082 está dentro de la dispersión entre colorantes (0,046–0,108). Lo robusto es «pocos > muchos» |
| Discusión, último ¶ | «The most direct improvements are therefore to read the raw 10-bit sensor output…» | «The correction is meant for instruments that, like this one, are read through processed camera output. Where the raw sensor output is accessible, reading it with dark-frame subtraction removes the tone curve [Burggraaff] and is the direct alternative…» | Decisión tuya (nivel 2): enmarcar sin datos nuevos. Responde a «¿por qué no RAW?» |
| Sec. IV ¶4 | «…although Fig. 3b motivates it on the calibration data» | «…; Table II gives the result without it (h = 0)» | Declaración según «Decir lo incómodo»: dónde está el resultado alternativo. La motivación con Fig. 3b queda en el ¶ anterior |
| Conclusión | «Its main limitations are… promising basis for field instruments» | estrategia transferible («the same form can be refitted… which remains to be tested; here, corrections with many more coefficients did not carry over to new chemistry») + «Field tests are the next step» | Cierre con lo que se abre, sin afirmar generalidad no probada |
| Introducción ¶3 | «Unlike a slope-and-bias correction, or the expansions with dozens of coefficients…» | «Corrections with more coefficients… transfer less well» | Anuncia el hallazgo; quita «dozens» (no verificable en el resumen de [Rivera-Rivera 2026]) |

### Estructura y relato
| Ubicación | Antes | Después | Motivo |
|---|---|---|---|
| Orden | II Instrumento → III Corrección → IV Protocolo → V Resultados | II Instrumento → III Muestras y medidas → IV Corrección → V Resultados | La corrección usaba muestras aún no descritas |
| Resumen | Empieza «We present SpecToGo»; una frase con cinco cifras | Plantilla de 7 pasos: problema (la concordancia en muestras no usadas se muestra poco) → SpecToGo → cómo funciona la corrección → cifra con punto de partida → hallazgo (≥ 6 coeficientes peor; 722 el peor) → límite (−10 % > 0,5) → lo que abre | «Contarlo»; error frecuente 4 |
| Resultados ¶1 | «Table II and Fig. 4 summarize the validation.» | «Without correction, SpecToGo already places the absorption bands close to those of the reference (Fig. 4)» | Párrafo que empieza por el hallazgo (error frecuente 9) |
| Sec. II | Referencia (Optizen) dentro de la descripción del instrumento | Pasa a Sec. III, con las condiciones de medida | Un tema por sección |
| Sec. IV ¶2 | «Fig. 3b shows the fit… If SpecToGo agreed… dotted diagonal» | «In Fig. 3b, where each point is… the points lie well above the identity line» | Más corto; mismo término que el pie («identity line») |

### Redacción (selección; el resto en `MonoSpectro_V1_diff_EN.docx`)
| Ubicación | Antes | Después | Motivo |
|---|---|---|---|
| Financiación | «within In situ monitoring of water quality…» | «through the project In situ monitoring…» | Gramática |
| Correspondencia | «( alex.rivera…)» | «(alex.rivera…)» | Espacio sobrante |
| Sec. II | «It has no Bayer filter, so…, and no infrared-cut filter» | «It has neither a Bayer filter nor an infrared-cut filter, so every pixel is an unfiltered intensity reading» | La coordinación colgaba al final |
| Sec. II | «the dispersion angle specified by the grating manufacturer: the first-order direction… ($\sin\theta_1=\lambda/d$…)» | «the first-order diffraction angle for 589 nm specified by the grating manufacturer» | Más corto; la ecuación no aportaba |
| Sec. II | «blank and sample can be acquired, and spectra viewed, from a phone… without a data cable» | «measurements are made from a phone or laptop» | Longitud |
| Sec. III | «The reference instrument is double-beam and tracks…, whereas on SpecToGo the same distilled-water blank, in the same cuvette, was remeasured» | «The double-beam reference tracks its blank continuously, whereas SpecToGo's distilled-water blank was remeasured, in the same cuvette, between samples» | Claridad |
| Ec. 2 | sin puntuación final | punto final | Estilo IEEE (ecuación en la frase) |
| Resumen | «food-dye solutions» | «food-coloring solutions» | Hoja de estilo (6 de 7) |

### Figuras y tablas
Sin cambios en las imágenes. Tabla I igual. Las cifras de la Tabla II, el texto y el resumen se comprobaron con `check_numbers.py` (20 comprobaciones; un fallo plantado en la tabla lo detecta).

### Referencias
- Las 14 originales existen (verificadas por DOI/arXiv). Ajustes de apoyo: [Pärt 2021] ahora apoya lo que dice («las plataformas desatendidas usan sensores in situ específicos»), no que los equipos de laboratorio «quedan descartados»; [Pereira 2019] es un fotómetro con sensor de luz del teléfono, no un espectrofotómetro; [Nandeshwar 2023] «urea in milk» (no «spiked food samples», no verificable); [Koohkan 2020] «the same dyes» (no «the same solutions») y se cita ahora también porque usó azul de metileno y rodamina B, dos de tus colorantes de validación; la frase «dye solutions of this kind are commonly used [Koohkan]» se aplicaba a colorantes alimentarios y la fuente usa sintéticos.
- Añadidas 7 de 10 verificadas por DOI: McGonigle 2018, Wilkes 2017, Chng 2021, Feng 2021, Kovarik 2020 (estado del arte de cámara/teléfono/Raspberry Pi), Feudale 2002, Bouveresse 1996 (transferencia de calibración). Laganovska 2020, Fearn 2001 y Zonios 2010 se probaron y se quitaron por espacio. Total: 21.
- DOI de arXiv añadido a [Rivera-Rivera 2026]; nombres de revista abreviados al estilo IEEE (24 entradas).

### Formato de la revista
- Agradecimientos con la declaración de IA (decisión tuya: solo edición): «The authors used Claude (Anthropic) for language editing of the manuscript and take full responsibility for its content.»
- IEEE Sensors Letters: máximo 4 páginas con al menos una columna de referencias y resumen gráfico obligatorio (guía consultada 2026-12-08). Las referencias pasan de ~0,6 a ~1,3 columnas.
- Sigue con `IEEEtran` como sustituto de `IEEE_lsens` (comentario de cabecera intacto).

### Versión ES
Traducción actualizada con los mismos cambios; mismas cifras que la EN (comprobado con código, solo difiere el formato decimal).

## 3. Decisiones de nivel 2
| Pregunta | Mi recomendación | Decisión de Alex | Hecho |
|---|---|---|---|
| Título | «Three Coefficients Bring a Low-Cost Camera Spectrophotometer Onto a Laboratory Absorbance Scale» | Mantener el actual | Mantenido. Riesgo: el editor no ve el hallazgo en el título |
| RAW | Enmarcar sin datos nuevos | Enmarcar | Discusión, último ¶; Introducción ¶3 |
| Declaración de IA | Texto + código y figuras | Solo edición | Agradecimientos. Si el código o las figuras se hicieron con IA, IEEE pide declararlo también |
| Referencias hasta una columna | Añadir ~10 y recortar | Añadir | 21 refs; recortes de texto de ~70 palabras; el resto de la extensión lo ajustas tú |

## 4. Pendientes de nivel 3
Ver `Pendientes_autor_MonoSpectro_V1.md` (P1–P7).

## 5. Comentarios confidenciales al editor y riesgos
Ninguno confidencial. Riesgos que un árbitro aún puede señalar: exactitud de longitud de onda (P1), incertidumbre de coeficientes y RMSE con n = 3 colorantes (P3), estabilidad entre días o unidades, datos espectrales no publicados (decisión anterior tuya; P6), ausencia de muestra real, título genérico.

## 6. Nota de coherencia (no se envía)
- [Rivera-Rivera 2026, arXiv 2610.09180] (FocalReview) usa como referencia un Thermo Genesys 30; este letter, el Optizen. Si el árbitro cruza ambos, conviene que la revisión no prometa cifras de SpecToGo distintas a las de aquí.
- Tu nota del vault dice que con RAW y dark, sin corrección, R² 0,95 y RMSE 0,018 en 6 colorantes diluidos, y que la corrección cuadrática del paper sobre RAW empeora 10–15 veces. El letter ahora deja claro que la corrección es para salida procesada; no afirmes en otro sitio que vale para RAW.

## 6b. Relato
- **Mensaje central antes:** difuso entre «presentamos un instrumento» y «tres coeficientes lo corrigen».
- **Después:** «Un espectrofotómetro de cámara de 166 € se equivoca sobre todo comprimiendo la escala de absorbancia; tres coeficientes con base física la corrigen en colorantes no usados para ajustarla (0,32 → 0,07), y las correcciones con más coeficientes lo hacen peor.» Repetido en resumen, final de la introducción, Resultados ¶2 y Conclusión.
- **Y / PERO / POR ESO:** Y = hay muchos instrumentos de bajo coste; PERO = se suelen validar con los mismos colorantes con que se calibran y la transferencia clásica pide patrones medidos en ambos equipos; POR ESO = tres coeficientes cuya forma sale de cómo la cámara registra la luz transfieren a química nueva y los modelos ricos no.
- **Títulos candidatos:** ver sección 3 (mantenido el actual).
- **Tres lectores (llm-council, un modelo, tres posturas):** editor 0,7 (a revisión; título débil), otro campo 0,75 (se entiende; RAW llega tarde), árbitro 0,65 (menor–mayor acotada). Detalle en `Comprobaciones/council_tres_lectores.md`.

## 7. Habilidades usadas
| Paso | Skill | Invocada | Qué encontró o cambió |
|---|---|---|---|
| 1 | claude-scientific-writer:venue-templates | sí | 4 págs. con ≥ 1 columna de refs; resumen gráfico obligatorio; plantilla IEEE_lsens; IA en Agradecimientos (fuente IEEE) |
| 2 | claude-scientific-writer:peer-review | sí | Intake READY; matriz de 9 afirmaciones (2 apoyadas, 5 parcialmente, 1 sin apoyo, 1 pendiente) |
| 2 | research-desk:paper-critique | sí | 5 problemas mayores (RAW, ranking con 3 colorantes, eje λ, orden, formato) |
| 2 | claude-scientific-writer:scientific-critical-thinking | sí | Unidad de inferencia = colorante (n = 3); riesgo de HARKing declarado; sobreajuste de modelos ricos como hallazgo |
| 2 | escribir-paper-cientifico («Contarlo») | sí | Mensaje difuso, resumen sin pasos 1–2 y 6–7, Resultados empezaba por «Table II» |
| 3 | research-integrity:research-integrity | sí | `check_numbers.py` (20 comprobaciones, control con fallo plantado); cifras no recalculables sin datos listadas en P2 |
| 4 | research-desk:citation-check | sí | 24 refs existen; 5 con apoyo parcial corregido; 1 sin verificar (P2) |
| 4 | claude-scientific-writer:citation-management | sí | BibTeX de 2 nuevas por DOI; validación sin errores reales (un falso positivo `\@ifclassloaded`) |
| 5 | AskUserQuestion | sí | 4 decisiones (sección 3) |
| 6 | copy-editing:style-sheet | sí | `Hoja_estilo_MonoSpectro.md`; 1 reemplazo |
| 6 | copy-editing:redline-edit | sí | Edición de nivel alto aplicada (diff: −647 / +736 palabras) |
| 6 | claude-scientific-writer:scientific-writing | sí | Reescritura sin añadir hechos; declaraciones revisadas |
| 6 | copy-editing:cut-to-length | sí | −72 palabras de cuerpo y 3 refs fuera; no llega a 4 págs. en IEEEtran (decides tú) |
| 7 | copy-editing:proofread | sí | **Ship** (0 erratas; 4 consultas al autor, no bloqueantes) |
| 9 | research-desk:llm-council | sí | Prueba de los tres lectores |

**No verificado:** compilación con la clase real `IEEE_lsens`, `newtx` e `IEEEtran.bst` (no instalados aquí; compilé con Times/mathptmx e `IEEEtranM.bst`, solo para comprobar); contenido completo de Workman 2018, Grasse 2016 y Koohkan 2020 (páginas bloqueadas; solo resúmenes); las cifras que dependen de los datos (no tuve acceso al repo de MonoSpectro).
