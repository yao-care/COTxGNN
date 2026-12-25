---
layout: default
title: Dexmedetomidine
parent: Solo Predicción del Modelo (L5)
nav_order: 213
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Dexmedetomidine: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nivel de evidencia L5). Indicación original: Dexmedetomidina"
monitor_inn: "dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Dexmedetomidine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Dexmedetomidina: De Dexmedetomidina (indicación no detallada en el registro) a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Dexmedetomidina es un agonista alfa-2 adrenérgico conocido por su uso en sedación en UCI y sedación de procedimientos. El registro sanitario colombiano solo consigna el nombre del principio activo como indicación.
El modelo TxGNN predice que podría ser efectivo para **síndrome nefrogénico de antidiuresis inapropiada**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dexmedetomidina (el registro solo indica el nombre del principio activo, sin texto de indicación clínica) |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 15) |
| Número de Registros Sanitarios | 15 (vigentes: 12) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Dexmedetomidina es un agonista alfa-2 adrenérgico. Puede suprimir la liberación de vasopresina y favorecer la diuresis, y esa es la base teórica de la predicción del modelo. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dexmedetomidine (traducción no oficial): «PRECEDEX es un agonista alfa 2-adrenérgico de acción central relativamente selectivo con propiedades sedantes. La selectividad alfa 2 se observa en animales tras la infusión intravenosa lenta de dosis bajas y medias (10-300 mcg/kg).» Texto original en inglés: "PRECEDEX is a relatively selective centrally acting alpha 2 -adrenergic agonist with sedative properties. Alpha 2 selectivity is observed in animals following slow intravenous infusion of low and medium doses (10-300 mcg/kg)." ([DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6), versión del 2026-06-17; consultado el 2026-11-20).

Sin embargo, el síndrome nefrogénico de antidiuresis inapropiada se origina por mutaciones con ganancia de función en el receptor V2 de vasopresina (AVPR2). Ese defecto actúa por debajo del punto de secreción de la hormona. Un efecto simpaticolítico central sobre la liberación de vasopresina no corregiría una alteración a nivel del receptor.

Por lo tanto, el vínculo mecanístico es débil y la predicción probablemente sea un artefacto del modelo TxGNN (aprendizaje profundo). El puntaje del modelo es muy alto (0.996), pero ninguna evidencia clínica o bibliográfica lo respalda.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-dexmedetomidine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los 5 registros sanitarios encontrados están **cancelados**; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dexmedetomidine-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19906735 | PRECEDEX®100MCG/1ML | SOLUCION INYECTABLE | DEXMEDETOMIDINA | Vigente |
| 20063203 | DEXDOR | SOLUCION INYECTABLE | DEXMEDETOMIDINA | Vigente |
| 20084133 | PRECEDEX® 400MCG/100ML (4MCG/ML) | SOLUCION INYECTABLE | DEXMEDETOMIDINA | Vigente |
| 20087299 | DEXMEDETOMIDINA 0.2 MG/ 2 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | DEXMEDETOMIDINA | Vigente |
| 20131283 | DEXMEDETOMIDINA 200 MCG/ 2 ML | SOLUCION INYECTABLE | DEXMEDETOMIDINA | Vigente |

Se muestran 5 de 15 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dexmedetomidine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dexmedetomidine los datos contienen 15 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 11 |
| Forma farmacéutica | INYECTABLES | 1 |
| Titular del registro | PFIZER S.A.S. | 2 |
| Titular del registro | LABORATORIOS DELTA S.A.S. | 2 |
| Titular del registro | BIOSPIFAR S.A. | 1 |
| Titular del registro | ADS PHARMA S.A.S. | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Titular del registro | LABORATORIO BIOSANO S.A. | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | DEXMEDETOMIDINA | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dexmedetomidine-1 -->

## Consideraciones de Seguridad

- **Enfermedades con relación de contraindicación en el grafo de conocimiento** (no provienen del texto del prospecto): trastorno hipertensivo, hipertensión, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus, cetoacidosis diabética, trastorno hipotensivo y bloqueo auriculoventricular.
- **Interacciones farmacológicas**: se identificaron 59 interacciones. Entre las de nivel moderado destacan morfina (incluida la liposomal), opio, dronabinol, nabilona, papaverina, sibutramina, difenoxilato, etanol, nitrito de amilo, diazóxido y fentolamina. Otras, como pantoprazol, lansoprazol, vancomicina, atropina, anfotericina B, cloruro de potasio, famotidina y ácido ursodesoxicólico, tienen nivel de gravedad no definido.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- El puntaje del modelo es alto, pero no hay ensayos ni publicaciones. El mecanismo de la enfermedad (defecto del receptor V2) no se corrige con la acción central de un agonista alfa-2, por lo que la predicción es poco creíble.
- El medicamento está comercializado en este país y cuenta con 12 registros sanitarios vigentes.

**Para avanzar se necesita:**
- Estudios preclínicos o de mecanismo que demuestren algún efecto sobre la función del receptor V2 o sobre la antidiuresis en este síndrome.
- Revisión del prospecto oficial para completar la información de seguridad.

<!-- review:begin co-lic-20261105-dexmedetomidine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Revisión del prospecto oficial para completar la información de seguridad. / Aclarar la situación regulatoria de los registros cancelados antes de cualquier desarrollo local." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dexmedetomidine-2 -->

**Nota sobre otras predicciones del mismo fármaco:** la indicación *trastorno de cefalea* (puntaje 0.9930) tiene mayor respaldo. Cuenta con un ensayo de Fase 3 completado (NCT04910477, n=90), un ensayo aleatorizado publicado (PMID 36651373) y una revisión sistemática de 2025 (PMID 41120897). Todo ello se limita a la cefalea pospunción dural con dexmedetomidina nebulizada. Esa vía obtuvo nivel L1 y recomendación *Proceed with Guardrails*, con vigilancia de bradicardia e hipotensión y confirmación en ensayos multicéntricos más grandes. La *migraña* (puntaje 0.9949) se mantiene como pregunta de investigación (L4), con un ensayo en reclutamiento (NCT07769255, n=146).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los 5 registros sanitarios encontrados están **cancelados**; no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria de los registros cancelados antes de cualquier desarrollo local" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 5 → 11 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-20 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

