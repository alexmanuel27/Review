# Informe de cambios — HavanaBay V4 (modo parcial)

**Manuscrito:** *What a public-data ensemble cannot see: water renewal in Havana Bay, Cuba* (título nuevo de Alex; antes *When model structure matters as much as the data…*)
**Revista objetivo:** Environmental Modelling & Software
**Recibido:** 2-dic-2026, `27c816c0-V3.zip` (tu numeración «V3»; en la carpeta de revisión es la **V4**). SHA-256 `401aa3f4…540d`. Paquete completo: `main.tex`, bib, clases y figuras.
**Modo:** parcial (no se indicó otro): mismo foco, mejoras aplicadas directamente.

---

## 1. Resumen ejecutivo

La V4 da el salto que pedía la V3: hiciste E1–E5 y además encontraste lo más valioso del artículo, la **comparación con las únicas observaciones de la bahía** (campañas de 2002 de JICA y Landsat 8/9). El resultado da la vuelta a la hipótesis del «freno térmico»: Landsat ve la bahía **más cálida** que el mar en invierno (+0,45 °C en el interior) y el modelo con flujo de calor la hace 2,54 °C **más fría**. Además, los 704 miembros son más salinos que la bahía observada, el canal está mucho menos estratificado y las corrientes son más débiles. El artículo ahora cuenta una historia coherente y honesta: lo que un ensamble no puede ver (una estructura omitida y un inventario de agua dulce incompleto).

Lo que he cambiado es poco y puntual (9 bloques en el diff): precisiones que un árbitro pediría y dos resultados de tus propios protocolos que faltaban en el texto.

**Estimación honesta:** revisión **menor a mayor acotada**. La ciencia y el encuadre son sólidos. El riesgo principal es que un árbitro diga «el modelo está mal calibrado en flotabilidad y no sabéis por qué» y pida la prueba que falta: **un modelo que mezcle menos** (X1). Si la haces (2–3 ejecuciones baratas), la revisión menor es probable.

## 2. Estado de los pendientes de la V3

| V3 | Estado | Comentario |
|---|---|---|
| Q1 5,3 frente a 5,2 d | **Resuelto** | Tu protocolo usa 5,308 d sin redondear: 5,3 es correcto |
| Q2 temperatura del mar > 28 °C en verano | **Superado** | La frase azul desapareció con la nueva §5.4 |
| E1 contraste T bahía − contorno | **Hecho** (Texto S4, Fig. S12) | ρ = −0,87 con la anomalía; el diagrama ΔS–ΔT no llega al umbral (+0,39 frente a +0,59) |
| E2 factorial calor × viento | **Hecho** | Interacción 0,13 d: el efecto no depende de los frentes fríos |
| E3 Landsat térmico | **Hecho** y decisivo | Contradice el estado invernal del modelo con flujo de calor |
| E4 interanual | **Hecho** (2016–2025) | El efecto existe en los 10 años, de 0,96 a 6,07 d |
| E5 ρ caudal–desplazamiento | **Hecho** | ρ = −0,53 (−0,68 a −0,33); el factor de crecimiento casi no depende del caudal |
| Comparación con JICA 2002 + prueba inversa | **Nuevo, tuyo** | El núcleo de la V4 |
| Resumen gráfico | Hay `graphical_abstract.pdf` en `figuras/` | No lo he revisado contra la V4: comprueba que refleja el nuevo mensaje |
| Enlaces | 3 `\ph{link_repo_sentinel2}` + 2 `\todo{DOI Zenodo}` | Siguen pendientes |

## 3. Diagnóstico (skills ejecutadas)

**`claude-scientific-writer:peer-review`**: admisión `READY_FOR_LOCAL_REVIEW`; matriz de 13 afirmaciones validada con `validate_claim_evidence.py` (`VALID_WITH_ALIGNMENT_GAPS`): 5 apoyadas, 5 en parte, 3 sin apoyo; 8 a resolver (CL03, CL05–CL10, CL13). Matriz en `Matriz_afirmaciones_HavanaBay_V4.csv`.

**`research-desk:paper-critique`**, contrastada con la matriz:

- **Cómo se lee:** «Un ensamble de Sobol con datos públicos da 6–10 días y apunta a los ríos, pero dos cosas que no ve —el flujo de calor y un inventario de agua dulce que se queda corto frente a las observaciones— pesan tanto como todo el ensamble». Coincide con lo que quieres decir.
- **Lo que sostiene el artículo** (protégelo): el contraste entre dispersión del ensamble y efecto de estructura **más** la confrontación con observaciones independientes, todo con lecturas fijadas antes (commits). Pocos artículos de EMS tienen esa disciplina.
- **Problemas mayores**, por orden:
  1. **La mezcla vertical se descarta sin probarla en la dirección que importa.** El texto decía que la causa «mezcla» no se había probado. En realidad tu protocolo de salinidad (H2) sí probó k–ε, 32 niveles y difusividad ×10: la salinidad superficial cambia ≤ 0,04. Pero todas esas pruebas **mezclan más**, y la hipótesis es que el modelo mezcla de más. La prueba inversa apunta ahí: la estratificación crece cada vez menos al duplicar el caudal (+1,03, +0,63, +0,36) y la corriente a 5 m casi no responde. → **X1**.
  2. **Las corrientes no miden la flotabilidad.** El texto hablaba de «cuatro magnitudes que miden la flotabilidad», pero la velocidad media del canal no es una de ellas. Además, la observada es casi uniforme en la vertical (15,9 / 16,3 / 17,1 cm s⁻¹), que no es la firma de un intercambio de dos capas. Puede incluir marea, viento o ruido del registro de 25 h. → Corregido en la redacción («tres magnitudes de flotabilidad y las corrientes»); **Q3** para los residuales observados.
  3. **La referencia del «cierre» cambia el veredicto.** Las fracciones 0,09 / 0,18 / 0,28 de 2002 se miden, como registraste, desde la mediana del ensamble (35,37). Desde el miembro central de 2016 (35,215), que comparte configuración con esas ejecuciones, salen 0,05 / 0,14 / 0,24. Con esa referencia, la última ya **no** pasa el 0,25. Las de 2016 sí van pareadas con el central. → Añadido al texto: es mejor que lo diga el artículo y no el árbitro.
  4. **El criterio de «reproducir» de la prueba inversa no está en el texto.** 31,84 frente a 31,25 puede caer dentro de la dispersión entre estaciones (la banda ±1 DE de la Fig. S1). El resumen y el *highlight* 4 dicen que no reproduce «ninguna» de las dos. → **Q4**.
  5. **Salinidad del contorno fija en 36.** Si el mar frente a La Habana en 2002 estaba en 35–35,5, una parte del desfase es del contorno y no del inventario. → **X2** (sin ejecuciones si hay una estación exterior en JICA o un producto de salinidad del mar).
- **Preguntas que hará un árbitro:** (i) ¿qué pasa con menos mezcla? (ii) ¿cuál era la salinidad del mar en dic-2002? (iii) ¿qué criterio define «reproducir»? (iv) ¿por qué la corriente observada es uniforme en la vertical? (v) si el modelo no tiene la flotabilidad real, ¿qué valor tienen los 7,8 días? Esta última ya la responde bien la Discusión: el mecanismo se mantiene y la cifra absoluta es condicional.

## 4. Cambios aplicados

| Ubicación | Antes | Después | Motivo |
|---|---|---|---|
| Pie Fig. 1 | «Four quantities that measure buoyancy» | «Three quantities that measure buoyancy, and the channel currents» | La velocidad no mide flotabilidad (problema 2) |
| §4.4, párr. 1 | «Everything that measures buoyancy… falls on the same side» | «The quantities that measure buoyancy… all fall on the same side…, and so do the currents» | Ídem |
| §4.4, párr. 1 | — | Se define el cierre (fracción de la brecha de 4,12) y se añade el resultado H2: k–ε, 32 niveles y difusividad ×10 cambian la salinidad superficial ≤ 0,04 | Resultado registrado que faltaba (CL08) |
| §4.4, párr. 1 | — | `\prov{}` (azul): perfiles de nov-2001, ±1 en 22 de 27 puntos, con gradiente más débil | Resultado favorable de tu `protocolo_analisis_x` que no estaba en el texto (CL13). **Confírmalo** (Q5) |
| §4.4, párr. 2 | — | «As registered, these fractions are measured from the ensemble median; from the 2016 central member… 0.05, 0.14 and 0.24» | Problema 3 (CL05) |
| §4.4, párr. 4 | «Four quantities from two independent sources» | «Salinity, stratification and temperature… and the channel currents with them» + «Making the model mix more leaves the surface salinity unchanged, but a model that mixes less has not been tried» | Problemas 1 y 2 |
| §5.1, párr. 1 | «shifts the median by as much again» | + «(5.4 days against a 5.3-day spread in the same 64 members)» | La dispersión citada justo antes (5,6–10,4 = 4,8 d) es de otros miembros (CL03) |
| §5.1, párr. 4 | «…consistent with the second cause, but we have not tested it» | Las pruebas estructurales solo hicieron mezclar **más**; menos mezcla, sin probar | CL08 |
| §5.2 | «at least five times shorter» | «about five times shorter» | 120/24,4 = 4,9 (CL10) |
| §5.4 | «which rules out the obvious rival» | «which makes the obvious rival… unlikely» | El viento climatológico tiene 2/3 de la intensidad real y entra en los flujos de calor; lo dice tu Texto S4 (CL09) |
| §5.5 | «Its effect on the stratification… has not been tested» | + «Net evaporation would make the model bay saltier still, widening the gap rather than closing it» | Un árbitro preguntará si E − P explica el desfase: va en contra |
| Fig. 7 (JICA) | Texto principal | **Suplemento, Fig. S1** | Repetía la Fig. 1b y la Tabla 6 (los mismos datos tres veces); la Fig. 1b ya los resume |
| Fig. 6 / S15 | `fig_heatflux.pdf` recortada con `trim` + `\todo` en español visible en el PDF | Dos archivos (`fig_heatflux_members.pdf`, `fig_heatflux_year.pdf`) recortados en vectorial; `\todo` eliminado | Tu nota «Chat técnico». **Queda la letra «(b)» dentro del panel**: regénerala sin letra (X5) |
| Tablas 6 y 7 | Desbordaban 17 y 54 pt | `\footnotesize`; encabezados de la Tabla 7 más cortos | Formato |

Cifras recalculadas y correctas: 30,19/2,14 = 14,1; 8 × 3,64 + 1,07 = 30,19; incrementos de estratificación +1,03 / +0,63 / +0,36; cierres 0,087 / 0,180 / 0,277 desde la mediana; 2016 pareado 0,176; volumen/edad ≈ 50 m³ s⁻¹. Resumen: 150 palabras (justo en el límite). *Highlights*: 65–81 caracteres.

## 5. Pendientes para el autor (nivel 3)

Detalle y criterio de «hecho» en `Pendientes_autor_HavanaBay_V4.md`. Lo más importante:
- **X1 (prioritario):** el modelo con **menos** mezcla.
- **X2:** salinidad del mar en dic-2002.
- **Q3:** corrientes residuales observadas.
- **Q4:** criterio de la prueba inversa.
- **Q5:** confirmar la frase en azul.

## 6. Riesgos que puede señalar un revisor

1. **Mezcla sin probar a la baja** (X1). Es el riesgo principal.
2. **Extensión:** unas 14 300 palabras de fuente con el suplemento; el texto principal acaba hacia la pág. 16. Si EMS lo pide, se puede recortar §5.3 (comparación caribeña), que es la más prescindible.
3. **El resumen termina en negativo.** «…so the gap is not a simple shortfall of river discharge» no deja la lección para EMS. Con 150 palabras no hay margen. Si quieres el cierre metodológico, sustituye la penúltima frase por algo como: «An ensemble's spread therefore bounds only the uncertainty it was given.» No lo he aplicado: es decisión tuya.
4. **Tosic 2019** (cifras de Cartagena) **no comprobada** en contenido: OpenAlex no tiene el resumen. Verifica 84 km², 23–33 d y 32,5 → 11,7 / 56,3 d en el artículo.

## 7. Habilidades usadas

| Paso | Skill | ¿Invocada? | Qué encontró o cambió |
|---|---|---|---|
| 1 Lectura | — | — | Leído entero, con compilación y revisión visual de las 26 páginas; protocolos consultados en tu repositorio público (`protocolo_2002`, `protocolo_salinidad_superficie`, `protocolo_analisis_x`) |
| 2 Diagnóstico | `claude-scientific-writer:peer-review` | **Sí** | Admisión validada; matriz de 13 afirmaciones (5 / 5 / 3) |
| 2 Diagnóstico | `research-desk:paper-critique` | **Sí** | 5 problemas mayores, 5 preguntas de árbitro (§3) |
| 3 Integridad | `research-integrity` | No | Cifras recalculadas con script (§4); cotejadas con tus protocolos, de los que salieron Q1 resuelto, H2 y los perfiles de 2001 |
| 4 Referencias | reference-lookup (`verify_bibtex`) | **Sí** (herramienta) | 16 referencias nuevas: 15 verificadas por DOI; USGS Landsat con año distinto en OpenAlex (2013, el DOI del producto; 2020 es la fecha de C2: se mantiene) |
| 4 Referencias | `research-desk:citation-check` | No | Lo cubrió `verify_bibtex`; contenido de Tosic 2019 sin verificar |
| 6 Redacción | `redline-edit` / `scientific-writing` | No | Cambios puntuales (9 bloques); la redacción ya se pulió a fondo en la V3 |
| 8 Prueba final | `copy-editing:proofread` | **Sí** | **Hold** solo por marcadores previstos (2 `\todo` DOI Zenodo, 3 `\ph`, 1 `\prov`); 0 palabras duplicadas, 0 referencias rotas; comparación con tu versión: ninguna cifra perdida (solo el parámetro `trim=338`) |

**No verificado:** las salidas del modelo; el contenido de Tosic 2019; el resumen gráfico frente al nuevo mensaje.
