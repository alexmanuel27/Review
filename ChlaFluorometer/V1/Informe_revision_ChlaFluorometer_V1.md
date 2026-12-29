# Evaluación de ChlaFluorometer V1

- **Artículo:** Characterization of a low-cost multispectral fluorometer: optical geometry and matrix effects in chlorophyll-a detection (plantilla IOP, revista sin definir)
- **Fecha:** 2026-12-16
- **Alcance:** solo evaluación, sin cambios al manuscrito. Basada en el PDF recibido (texto, ecuaciones y figuras) y en una búsqueda bibliográfica breve. No usa los datos del repositorio `Fluorometer`.
- **Archivo evaluado:** `ChlaFluorometer_V1_original.pdf` (SHA-256 en `SHA256_ChlaFluorometer_V1.txt`)

## Veredicto: revisión mayor, con riesgo de rechazo

El tema interesa y las conclusiones son prudentes. El problema es que varias cifras centrales no cuadran entre sí dentro del propio documento, y un árbitro puede verlo sin pedir los datos.

| Criterio | Valoración |
|---|---|
| Originalidad | Media-baja |
| Solidez de los resultados | Baja |
| Reproducibilidad | Baja |
| Redacción y estructura | Buena |
| Figuras | Media |

## Puntos fuertes

- Compara las dos geometrías con los mismos extractos y las mismas mezclas con caolín.
- Reconoce que a 180° se cuela luz de excitación, y trata de modelarla.
- No presenta las estimaciones en cultivos como clorofila real.

## Problemas graves

### 1. Las concentraciones de las Figs. 2 y 5 no coinciden
- La Fig. 2 va de 0,15 a 3,00 µg/mL, con puntos equiespaciados. La Fig. 5 va de unos 0,44 a 3,18, con puntos irregulares y las mismas señales.
- Digitalizando el canal de 680 nm de la Fig. 5 (19 de los 20 puntos; dos se solapan) y ajustando un cuadrático:

| Geometría | R² obtenido | R² del suplemento | Intercepto obtenido | Intercepto publicado |
|---|---|---|---|---|
| 90° | 0,9975 | 0,9975 | 0,2 u.a. | 13,37 u.a. (ec. 5) |
| 180° | 0,9959 | 0,9961 | −1,3 u.a. | no se da |

- Hay dos escalas de concentración sin explicar, y de ellas dependen la Tabla 1, la ec. 5 y los LOD.

### 2. La Fig. 4B no usa la ec. 5

| Señal (u.a.) | Valor publicado (µg/mL) | Con la ec. 5 | Con −6,57c² + 56,98c, sin intercepto |
|---|---|---|---|
| 6,17 | no se da en el texto | −0,120 | 0,110 |
| 14,49 | 0,262 | 0,019 | 0,262 |
| 21,20 | 0,390 | 0,135 | 0,390 |

- Los valores publicados solo salen si se quita el intercepto. Con la ec. 5, ningún cultivo entra en el rango calibrado (0,15–3,0 µg/mL).

### 3. «La diferencia baja del 47 % al 9 %» es engañoso
- Compara la pendiente de dos funciones distintas en un solo punto. Las cifras 56,98 y 51,74 son derivadas en 0,15 µg/mL, no en cero como dice el texto; en cero serían 58,96 y 55,62.
- La señal corregida a 180° es entre el 36 % (a 0,15 µg/mL) y el 73 % (a 3,0) de la de 90°.
- El resultado depende de *a*, que la curva de 680 nm no permite comprobar: al reajustar el modelo publicado con *a* entre 0 y 0,4, la curva cambia como máximo 0,24 u.a., frente a un residuo de 2,19, mientras *S* pasa de 43,8 a 65,9.
- La Fig. 6 usa 14 de los 20 puntos (hasta 2,1 µg/mL) sin decirlo.

### 4. El caolín está mal interpretado
- El caolín solo baja la señal de 53,35 a 6,00 y 3,18 u.a.: elimina cerca del 90 % de la luz que se cuela.
- Según el modelo del artículo, a 3 µg/mL la fuga aporta unas 27 u.a. Perderla supondría unas 24–25 u.a. (19–20 si se escala a esa sesión), más que la caída observada de 11,5 y 15,4. La caída del 12–16 % a 180° se explica sin pérdida de fluorescencia.
- El mismo extracto de 3 µg/mL da un 21 % menos a 90° (102,51 frente a 130,49) y un 23 % menos a 180° (95,27 frente a unas 123 del modelo) que en la calibración, y no se comenta.
- Solo hay una concentración de clorofila y dos de caolín, sin medida de turbidez.

### 5. Los cultivos no responden a la pregunta
- No hay clorofila de referencia, como reconoce el texto.
- No se dice con qué geometría se midieron, aunque el resumen promete todas las muestras en ambas.

### 6. No hay réplicas independientes
- Es un solo extracto, y las tres «réplicas» son recolocaciones de la cubeta. La validación cruzada usa la misma serie.

## Novedad
Leeuw, Boss y Wright (2013, *Sensors*, doi:10.3390/s130607872) ya probaron extracto de espinaca, células vivas y arcilla en un fluorómetro de bajo coste, y no se les cita.

## Problemas menores
- *b* tiene tres valores: 0,26 (ec. 6), 0,2450 (texto de S2) y 0,2550 (ec. 9). Solo 0,2450 es coherente con S/b = 227,03.
- El suplemento dice que los demás canales a 180° tienen «limited monotonicity», pero en la Fig. 5 casi todos bajan de forma continua. Que también bajen 860–940 nm, donde la clorofila no absorbe, es la mejor prueba de la fuga, y no se usa.
- Los canales de 410 y 435 nm aparecen saturados a 180° en la Fig. 5 y el texto no lo menciona.
- La corrección empeora el LOD (de 0,115 a 0,140 µg/mL), no se comenta, y cada LOD usa una σ distinta.
- Se llama «low-cost», pero no da el coste. Tampoco indica la ganancia ni el tiempo de integración del sensor.
- El pie de la Fig. 2D anuncia una comparación que no aparece. La Fig. 3B dice cambio relativo, pero el eje está en u.a. La leyenda de la Fig. 2C tapa puntos.
- El texto remite a S1 para la ley de Beer-Lambert, que está en S2.
- La simulación S3 no aporta al argumento.
- Falta la revista, y los datos solo se ofrecen «upon request».

## Lo más importante para la primera autora
Los puntos 1 y 2: son errores verificables y afectan a las cifras principales.

## Sin verificar
- Las 17 referencias, una a una.
- La búsqueda de trabajos rivales fue breve y no es exhaustiva.
- Los valores leídos de la Fig. 5 proceden de la imagen, con la precisión que eso permite.
