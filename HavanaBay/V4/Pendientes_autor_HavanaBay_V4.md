# Pendientes del autor — HavanaBay V4

Por orden de impacto. «Hecho» = el criterio para cerrarlo.

## X1. Un modelo que mezcle menos (prioritario)
**Por qué:** las tres pruebas de turbulencia (k–ε, 32 niveles, difusividad ×10) solo hacen mezclar *más* y no cambian la salinidad superficial (≤ 0,04). La hipótesis abierta es que el modelo mezcla *de más*: la estratificación crece cada vez menos al duplicar el caudal y la corriente a 5 m no responde.
**Qué hacer:** con el caso de 2002 (ríos + drenajes + escorrentía, ríos en superficie), 2–3 ejecuciones de 122 días: (a) difusividad y viscosidad mínimas ×0,1 (10⁻⁷ m² s⁻¹); (b) esquema de transporte de orden superior / menos difusivo (p. ej. TVD² o WENO en SCHISM, si no lo usas ya); (c) opcional: (a) + QFAC = 4. Fija la lectura antes (commit), como siempre.
**Coste:** unas 60–80 horas-núcleo por ejecución.
**Hecho:** estratificación del canal y salinidad superficial de dic-2002 de cada ejecución en la Tabla 6/7. Una frase en §4.5 y §5.1:
- si la estratificación sube hacia 3,7–5,5, la causa principal es la mezcla del modelo;
- si no sube, el inventario o el contorno quedan como causa más probable.

## X2. Salinidad del mar en diciembre de 2002
**Por qué:** el contorno está fijo en 36. Si el agua que entraba en 2002 tenía 35–35,5, parte del desfase de 4,12 es del contorno.
**Qué hacer:** buscar en JICA 2004b una estación exterior o la salinidad «de referencia del mar»; si no la hay, un producto público (Copernicus GLORYS12 o SMAP/SMOS) frente a la bocana en dic-2002.
**Hecho:** una frase en §4.4 con la salinidad del mar y cuánto del desfase explicaría (desfase − (36 − S_mar)).

## Q3. Corrientes residuales observadas
La velocidad media observada (15,9 / 16,3 / 17,1 cm s⁻¹) es casi uniforme en la vertical. ¿JICA da la corriente **residual** (neta) por niveles? Si sí, compárala con la del modelo (7–9 hacia fuera en superficie, 1,6–2,0 hacia dentro en el fondo): es la medida que corresponde al intercambio de dos capas. Si no, añade en §4.4 que la media de rapidez incluye marea y viento.
**Hecho:** la cifra residual en la Tabla 6, o la frase.

## Q4. Criterio de «reproducir» en la prueba inversa (commit 87185cd)
El texto dice «by the reading of the protocol, the observations are not reached», pero no da el criterio. 31,84 frente a 31,25 puede quedar dentro de la banda ±1 DE de las estaciones.
**Hecho:** criterio en una frase en §4.5 (p. ej. «within X of the observed mean and stratification within 3.7–5.5»). Si la salinidad sí entra en el criterio, el resumen y el *highlight* 4 deben decir «reproduces the salinity but not the stratification».

## Q5. Confirmar la frase azul de §4.4
La saqué de tu `protocolo_analisis_x.md` (perfiles de la tabla 4.11, nov-2001: ±1 en 22 de 27 comparaciones, gradiente más débil). Confirma qué ejecución es y quita el `\prov{}`, o reformula.

## X5. Figura del flujo de calor
He separado `fig_heatflux.pdf` en dos archivos recortados (texto principal y Fig. S15), pero el panel del texto principal conserva la letra «(b)». Regenera las dos figuras sin letra de panel.

## Otros
- DOI de Zenodo (2 `\todo`) y `link_repo_sentinel2` (3 `\ph`).
- Resumen gráfico: comprobar que refleja el mensaje de la V4 («lo que el ensamble no ve»), no el freno térmico.
- Tosic 2019: verificar en el artículo 84 km², 23–33 d y 32,5 → 11,7 / 56,3 d.
- Opcional: decidir si el resumen termina con la lección metodológica (ver informe §6.3).

## Prompt autocontenido (para resolver X1–Q5 con otra IA o tu agente del repositorio)
> En el repositorio Modelo-hidrodin-mico (SCHISM, bahía de La Habana): (1) congela en `docs/` un protocolo para dos ejecuciones del caso de 2002 con menos mezcla (difusividad y viscosidad mínimas ×0,1; esquema de transporte menos difusivo), con la lectura fijada antes: estratificación del canal frente a 3,7–5,5 y cierre de la salinidad superficial frente a 4,12. Lánzalas y reporta S11 y ΔS del canal (10–20 dic y 2–31 dic). (2) Busca en JICA 2004b (tablas 4.11 y 4.19) una salinidad del mar o de una estación exterior; si no existe, extrae GLORYS12 frente a la bocana en diciembre de 2002. (3) Extrae, si existen, las corrientes residuales por nivel de la estación del canal. (4) Escribe el criterio exacto de «alcanzar las observaciones» del commit 87185cd. No cambies umbrales ya registrados; declara cualquier desviación.
