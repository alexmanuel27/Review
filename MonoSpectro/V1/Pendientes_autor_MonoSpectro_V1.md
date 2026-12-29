# Pendientes para el autor — MonoSpectro V1

Lo que no puedo hacer sin tus datos o tu decisión. Por prioridad.

| # | Qué falta | Por qué importa | Qué hacer | Hecho cuando |
|---|---|---|---|---|
| P1 | Exactitud del eje de longitud de onda | El texto dice que las líneas de Hg (405–578 nm) se usaron «for the wavelength axis», pero la Tabla I no da el residuo; RC queda a −13 nm | Calcular el residuo (media y máximo, nm) de las líneas de Hg frente al ajuste cuadrático, con la misma calibración que produjo los datos | Fila «Wavelength accuracy ±x nm (Hg lines)» en la Tabla I |
| P2 | Confirmar tres cifras | «2.1 times… 4.9 times» (Sec. IV) no dice qué estadístico es (en Sec. V es «median»); los máximos sin corregir (0.24, 0.44, 0.31) parecen de espectros sin suavizar, porque aplicar la Ec. 2 a ellos da 0.55/1.55/1.18 y la Fig. 4 muestra ~0.54/1.45/1.07; «expansions… used for camera-based platforms in [16]»: el resumen de arXiv no las menciona | Confirmar con `tools/reanalysis_clean.py` | Texto: «median ratio» si lo es; «unsmoothed» si lo son; sección de [16] confirmada |
| P3 | Incertidumbre con n = 3 colorantes | Un árbitro pedirá intervalo de g0, g1, h y del RMSE | Bootstrap por muestras de calibración (o leave-one-sample-out) para los coeficientes; RMSE por colorante ya está | Una frase con los intervalos en Sec. IV |
| P4 | Extensión | 4 págs. + ~7 refs en la 5.ª con IEEEtran | Compilar con `IEEE_lsens` (9 pt) y, si sobra, recortar texto, no refs (mínimo 1 columna) | PDF de 4 págs. con la clase real |
| P5 | Declaración de IA | Elegiste «solo edición»; IEEE pide declarar también código y figuras generados con IA | Si los scripts o figuras se hicieron con IA, ampliar la frase | Frase final aprobada |
| P6 | Datos espectrales | Decidiste no publicarlos; árbitros de IEEE Sensors suelen pedirlos | Opción: subir los espectros de calibración y validación (sin concentraciones) al GitLab | Decisión tomada |
| P7 | Resumen gráfico | Rótulo «Raspberry Pi4» | Cambiar a «Raspberry Pi 4» en `Presentation1.pptx` y exportar | Imagen corregida |

## Prompt para resolverlo con otra IA
> Trabaja en el repo `MonoSpectro` y en el manuscrito `MonoSpectro_calibration_transfer.tex`. No inventes ninguna cifra: toda cifra nueva sale de un script del repo que puedas ejecutar y nombrar. (1) Con los datos de las líneas de Hg, calcula el residuo medio y máximo en nm del ajuste píxel→λ usado para los datos del paper y añade una fila «Wavelength accuracy» a la Tabla I. (2) Con `tools/reanalysis_clean.py`, confirma qué estadístico da «2.1 times» y «4.9 times» y si los máximos sin corregir 0.24/0.44/0.31 son de espectros suavizados o no; ajusta el texto. (3) Calcula intervalos bootstrap (≥ 1000 réplicas, remuestreando las 9 muestras de calibración) de g0, g1 y h y añade una frase en la Sec. IV. No cambies ninguna otra cifra ni conclusión.
