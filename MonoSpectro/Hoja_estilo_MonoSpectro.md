# Hoja de estilo — MonoSpectro (IEEE Sensors Letters)

Documentos: D-A `MonoSpectro_calibration_transfer.tex` (EN), D-B `MonoSpectro_transferencia_calibracion_ES.tex` (ES, traducción de trabajo, no se envía). Base: 1) decisiones de Alex; 2) IEEE Editorial Style Manual; 3) uso del manuscrito (recuento con código, 2026-12-08); 4) valores por defecto del plugin.

## Decisiones (EN)
| Elemento | Forma elegida | Base | Recuento en V1 recibida |
|---|---|---|---|
| Ortografía | US (color, coloring) | uso 9/9 | — |
| Nombre del instrumento | SpecToGo (nunca «the device», «MonoSpectro» en el texto) | Alex | — |
| Instrumento comercial | «reference instrument» o «the reference» tras la 1.ª mención (K LAB Optizen Alpha) | uso 3; variantes sueltas «commercial laboratory spectrophotometer», «laboratory reference», «commercial one», «benchtop» unificadas salvo en resumen/conclusión donde se describe | 3 + 5 variantes |
| Calibrantes | «food colorings» / «food-coloring solutions» | uso 6/7; «food-dye solutions» (resumen) → «food-coloring solutions» | 6 vs 1 |
| Validación | «validation dyes» (Congo red, methylene blue, rhodamine B; minúscula) | uso | — |
| Lecturas | «uncorrected» / «corrected» | uso | — |
| Métricas | RMSE (definida en resumen y cuerpo); «pooled $R^2$» | uso 6/6 | — |
| Compuestos | low-cost, slope-and-bias, per-wavelength (adjetivo), single-board, global-shutter, order-sorting, double-beam, 3D-printed | uso | per-wavelength 3 + «Per wavelength» (etiqueta de tabla, se mantiene) |
| Referencias cruzadas | Fig.~, Table~, Eq.~, Section~ + romano | IEEE | — |
| Rangos | \SIrange{420}{780}{\nano\meter}; «0.5 to 1», «2--13 nm» con en dash en texto | uso | — |
| Absorbancia | sin unidad («an absorbance of 0.5»); «absorbance units» solo para RMSE en el resumen | uso | — |
| Decimales | punto (EN); coma (ES) | idioma | — |
| Porcentajes | \SI{10}{\percent} | uso | — |

## Términos ES (D-B)
colorantes alimentarios · colorantes de validación · instrumento de referencia · sin corregir / corregido · RMSE · $R^2$ conjunto · luz parásita · curva de tono · filtro separador de órdenes · ganancia por longitud de onda.

## Buscar y reemplazar aplicado
`food-dye solutions` → `food-coloring solutions` · D-A · 1.
