---
layout: default
title: Labetalol
parent: Solo Predicción del Modelo (L5)
nav_order: 369
evidence_level: L5
indication_count: 3
monitor_inn: "labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-11-24
description: "Labetalol: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). Indicación original: LABETALOL"
---

# Labetalol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Labetalol: bloqueador adrenérgico alfa-1 y beta → Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Labetalol es un antihipertensivo que combina el bloqueo de receptores alfa-1 y beta adrenérgicos, y está registrado en Colombia en solución inyectable.
El modelo TxGNN predice que podría ser útil para **enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)**.
Hasta ahora no hay **ensayos clínicos** ni **publicaciones** que respalden esta dirección; el apoyo es solo la predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LABETALOL |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0,9908 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Labetalol (traducción no oficial): «El labetalol tiene actividad bloqueante alfa1-adrenérgica competitiva y actividad bloqueante beta-adrenérgica competitiva. En el ser humano, se ha estimado que la relación entre el bloqueo alfa y el bloqueo beta es de aproximadamente 1:7 tras la administración intravenosa.» Texto original en inglés: "Labetalol has both competitive alpha1-adrenergic blocking and competitive beta-adrenergic blocking activity. In man, the ratio of alpha- to beta-blockade has been estimated to be approximately 1:7 following intravenous administration." ([DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55), versión del 2025-12-19; consultado el 2026-11-19). Según la información conocida, labetalol bloquea los receptores alfa-1 y beta adrenérgicos. Esto reduce la resistencia vascular periférica y la presión arterial.

La enfermedad renal hipertensiva maligna es un daño renal causado por elevaciones graves y sostenidas de la presión arterial. Mecanísticamente, un fármaco que reduce la presión arterial de forma rápida y controlada podría ser relevante para este daño de órgano blanco. Cualquier uso real se apoyaría en el efecto antihipertensivo general, no en un efecto renal específico demostrado.

El puntaje del modelo es alto (0,9908), pero no hay estudios que evalúen la enfermedad renal hipertensiva maligna con labetalol. Los resultados renales (función renal, progresión, proteinuria) requerirían evidencia propia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20004699 | TRANDATE® LABETALOL CLORHIDRATO 100 MG SOLUCION INYECTABLE | SOLUCION INYECTABLE | LABETALOL | Vigente |
| 20068280 | PRESEQUIL | SOLUCION INYECTABLE | LABETALOL | Vigente |
| 20087030 | LABETALOL CLORHIDRATO 100MG / 20MLSOLUCION INYECTABLE | SOLUCION INYECTABLE | LABETALOL | Vigente |
| 20090031 | DUOBLOQ 100 MG / 20 ML | SOLUCION INYECTABLE | LABETALOL | Vigente |
| 20104881 | DIBLOREC | SOLUCION INYECTABLE | LABETALOL | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Labetalol figura como comercializado en Colombia, en la forma farmacéutica de solución inyectable. Los registros sanitarios individuales los incorpora el sistema a partir de los datos regulatorios locales.

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 241 interacciones. Entre las principales:
  - **Mayores**: epinefrina y dolasetrón.
  - **Moderadas**: hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona, morfina, atropina, cimetidina, canagliflozina, dapagliflozina, clorpropamida y diciclomina, entre otras.
  - **Menores**: ácido acetilsalicílico y óxido de magnesio.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- La predicción no tiene ensayos clínicos ni publicaciones que estudien directamente esta enfermedad, por lo que el nivel de evidencia es L5.
- El puntaje alto del modelo no basta por sí solo para avanzar.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre labetalol en hipertensión maligna y daño renal hipertensivo.
- Datos del mecanismo de acción y de seguridad del prospecto (advertencias y contraindicaciones), hoy no disponibles en los datos compilados.
- Evaluación de la compatibilidad de vía de administración y de la similitud con el uso aprobado.
- Evidencia de desenlaces renales (función renal, proteinuria, progresión) antes de considerar un estudio clínico.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

