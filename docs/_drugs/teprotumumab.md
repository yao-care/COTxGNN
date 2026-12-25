---
layout: default
title: Teprotumumab
parent: Solo Predicción del Modelo (L5)
nav_order: 614
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Teprotumumab: nueva indicación predicha, Monosomía X (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo repite el nomb…"
monitor_inn: "TEPROTUMUMAB"
predicted_indications: ["monosomy X", "esophageal varices without bleeding", "esophageal varices with bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
---

# Teprotumumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Teprotumumab: De Indicación No Especificada a Monosomía X
{: .text-alpha }

## Resumen en Una Frase

Teprotumumab es un anticuerpo monoclonal anti-IGF-1R; en los datos compilados la indicación aprobada figura solo como el nombre del fármaco, sin texto descriptivo.
El modelo TxGNN predice que podría ser efectivo para **monosomía X** (síndrome de Turner), pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción.

<!-- review:begin co-lic-20261105-teprotumumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Teprotumumab es un anticuerpo monoclonal anti-IGF-1R que contó con un registro sanitario en Colombia (TEPEZZA®), actualmente cancelado; en los datos compilados la indicación aprobada figura solo como el nombre del fármaco, sin texto descriptivo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-teprotumumab-2 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo repite el nombre "Teprotumumab"); la evaluación mecanística lo describe como aprobado para enfermedad ocular tiroidea |
| Nueva Indicación Predicha | Monosomía X |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Teprotumumab es un anticuerpo monoclonal que bloquea el receptor del factor de crecimiento similar a la insulina tipo 1 (IGF-1R). Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Teprotumumab (traducción no oficial): «El mecanismo de acción del teprotumumab-trbw en pacientes con enfermedad ocular tiroidea no se ha caracterizado completamente. El teprotumumab-trbw se une al IGF-1R y bloquea su activación y señalización.» Texto original en inglés: "Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling." ([DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce), versión del 2026-09-28; consultado el 2026-11-19).

**En este caso la razonabilidad biológica es débil.** No se identificó un vínculo mecanístico plausible entre el bloqueo de IGF-1R y la monosomía X. El tratamiento del síndrome de Turner se basa en hormona de crecimiento y reemplazo estrogénico, y el eje IGF-1/IGF-1R favorece el crecimiento; por ello, bloquear IGF-1R sería esperablemente contraproducente frente a la terapia de crecimiento.

El puntaje alto (0.9979) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, probablemente las del grupo del síndrome de Turner, y no evidencia biológica ni un mecanismo demostrado. Lo mismo aplica a otras predicciones del modelo (síndrome de Turner por anomalías estructurales del X, monosomía X en mosaico, disgenesia gonadal mixta, varices esofágicas, enfermedad varicosa, entre otras), todas de nivel L5 y sin evidencia clínica.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20234945 | TEPEZZA® 500MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TEPROTUMUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-teprotumumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Teprotumumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | AMGEN BIOTECNOLOGICA S.A.S. | 1 |
| Descripción ATC | TEPROTUMUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-teprotumumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 45 interacciones potenciales, todas de nivel moderado en las muestras disponibles (fuente: DDInter). Corresponden sobre todo a antidiabéticos, entre ellos acarbosa, metformina, pioglitazona, glimepirida, glipizida, glibenclamida, insulina humana, inhibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina, ertugliflozina), inhibidores de DPP-4 (alogliptina, saxagliptina, linagliptina) y agonistas de GLP-1 (albiglutida, dulaglutida, exenatida, semaglutida). Esto sugiere vigilar el control glucémico si se usa en pacientes diabéticos.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura. Además, el mecanismo (bloqueo de IGF-1R) iría en contra de la terapia de crecimiento usada en síndrome de Turner.

<!-- review:begin co-lic-20261105-teprotumumab-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el mecanismo (bloqueo de IGF-1R) iría en contra de la terapia de crecimiento usada en síndrome de Turner. El único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-teprotumumab-3 -->

**Para avanzar se necesita:**
- Revisión del mecanismo de acción y de un posible vínculo biológico con la monosomía X, o priorizar otras predicciones con mejor sustento
- Búsqueda sistemática de literatura y ensayos clínicos (incluidos estudios preclínicos)
- Obtención del prospecto de INVIMA para evaluar advertencias y contraindicaciones

<!-- review:begin co-lic-20261031-teprotumumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Obtención del prospecto de INVIMA para evaluar advertencias y contraindicaciones / Aclarar la situación regulatoria (registro cancelado) y la disponibilidad del producto en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-teprotumumab-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registro cancelado) y la disponibilidad del producto en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "que contó con un registro sanitario en Colombia (TEPEZZA®), actualmente cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

