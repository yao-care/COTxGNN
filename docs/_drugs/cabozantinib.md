---
layout: default
title: Cabozantinib
parent: Solo Predicción del Modelo (L5)
nav_order: 126
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Cabozantinib: nueva indicación predicha, Liposarcoma (nivel de evidencia L5). Indicación original: Cabozantinib"
monitor_inn: "CABOZANTINIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
---

# Cabozantinib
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

## Cabozantinib: De Indicación Registrada (sin texto descriptivo) a Liposarcoma
{: .text-alpha }

## Resumen en Una Frase

Cabozantinib es un inhibidor oral de múltiples cinasas que figura en los datos del INVIMA como CABOMETYX 40 mg, cuyo registro sanitario no incluye un texto de indicación descriptivo.
El modelo TxGNN predice que podría ser efectivo para **liposarcoma**, con **1 ensayo clínico** (no específico de liposarcoma) y **1 publicación** que respaldan esta dirección de forma indirecta.

<!-- review:begin co-lic-20261105-cabozantinib-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Cabozantinib es un inhibidor oral de múltiples cinasas que se comercializó en Colombia como CABOMETYX 40 mg, aunque su único registro sanitario está cancelado y no incluye un texto de indicación descriptivo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se reformuló el texto que quedó tras la eliminación para que la frase se lea completa. Actualizado el 2026-12-01: se eliminaron cifras o estados fijos de los registros sanitarios; el estado actual está en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cabozantinib-2 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Cabozantinib (el registro solo indica el nombre del principio activo, sin texto de indicación) |
| Nueva Indicación Predicha | Liposarcoma |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

> **Nota:** La evaluación de liposarcoma se clasifica como pregunta de investigación. Entre las predicciones del modelo, la indicación con mayor respaldo clínico es el carcinoma renal (ver más abajo), pero corresponde a un uso ya establecido y no a un reposicionamiento genuino.

---

## ¿Por qué es Razonable esta Predicción?

Cabozantinib inhibe varias cinasas, entre ellas MET, VEGFR2, AXL y RET. Estas vías participan en la angiogénesis y en la progresión tumoral de los sarcomas. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cabozantinib (traducción no oficial): «Los ensayos bioquímicos o celulares in vitro, o ambos, han demostrado que el cabozantinib inhibe la actividad tirosina cinasa de MET, VEGFR-1, -2 y -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3 y TIE-2. Estos receptores con actividad tirosina cinasa intervienen tanto en la función celular normal como en procesos patológicos, como la oncogénesis, la metástasis, la angiogénesis tumoral, la farmacorresistencia y el mantenimiento del microentorno tumoral.» Texto original en inglés: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), versión del 2025-10-19; consultado el 2026-11-19).

La relación con la indicación original es indirecta: el registro colombiano no detalla una indicación, pero cabozantinib es un antineoplásico dirigido. Los sarcomas de tejidos blandos, entre ellos el liposarcoma, comparten dependencia de la angiogénesis y de la señalización por cinasas, lo que haría plausible su actividad. Además, su combinación con inhibidores de puntos de control inmunitario podría modular el microambiente tumoral.

Sin embargo, la evidencia directa específica para liposarcoma es limitada. El ensayo disponible incluye sarcomas de tejidos blandos en general, y el estudio publicado es de fase 1 con radioterapia en sarcomas de extremidades.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Fase 2 | Activo, sin reclutamiento | 66 | Ensayo aleatorizado que compara ipilimumab + nivolumab con la misma combinación más cabozantinib en sarcoma de tejidos blandos avanzado. No es específico de liposarcoma y aún no tiene resultados. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Ensayo fase 1 | American Journal of Clinical Oncology | Evalúa la seguridad de cabozantinib neoadyuvante concurrente con radioterapia en sarcomas de tejidos blandos de extremidades, dado el temor a fístulas o perforaciones. |

---

<!-- review:begin co-lt-20261225-cabozantinib-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Cabozantinib como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #130 | 2018-06-10 – 2026-07-31 |
| [NCT04586231](https://clinicaltrials.gov/study/NCT04586231) | A Study of Belzutifan (MK-6482) in Combination With Lenvatinib Versus Cabozantinib for Treatment of Renal Cell Carcinoma (MK-6482-011) | Phase 3 | Active Not Recruiting | 747 | Fundacion Colombiana de Cancerología Clinica Vida ( Site 0505) · Sociedad De Oncologia Y Hematologia Del Cesar-Oncology ( Site 0508) · Instituto Nacional de Cancerología-Clinical Oncology ( Site 0500) y 1 centro(s) más | 2021-02-25 – 2027-02-11 |
| [NCT07293351](https://clinicaltrials.gov/study/NCT07293351) | A Study to Evaluate the Safety, Tolerability, and Efficacy of Pumitamig Alone or in Combination With Other Agents in Participants With Advanced Renal… | Phase 1/2 | Recruiting | 474 | Local Institution - 0052 | 2026-03-26 – 2031-11-26 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-cabozantinib-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20172869 | CABOMETYX 40 MG | TABLETA RECUBIERTA | CABOZANTINIB | Vigente |
| 20261656 | CEBACTAM® 60 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | CABOZANTINIB | Vigente |
| 20261739 | CEBACTAM® 40 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | CABOZANTINIB | Vigente |
| 20262880 | CEBACTAM® 20 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | CABOZANTINIB | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina cinasas múltiples) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma, función hepática y renal, electrolitos, presión arterial |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-cabozantinib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cabozantinib los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 4 |
| Titular del registro | PROCAPS S.A. | 3 |
| Titular del registro | IPSEN PHARMA | 1 |
| Descripción ATC | CABOZANTINIB | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cabozantinib-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** Se identificaron 100 interacciones en total. Entre las de nivel **Mayor** destacan: ácido acetilsalicílico, cisaprida, claritromicina, dolasetrón, granisetrón y levofloxacino. Entre las de nivel **Moderado**: loperamida, aprepitant, dexametasona, bisacodilo, aceite de ricino, clotrimazol, fenfluramina, lactulosa y citrato de magnesio. Fidaxomicina es de nivel **Menor**.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para liposarcoma solo existe un ensayo de fase 2 no específico y un estudio de fase 1 centrado en seguridad, sin resultados de eficacia. Además, faltan datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-cabozantinib-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y faltan datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cabozantinib-3 -->

**Para avanzar se necesita:**
- Datos de eficacia específicos en liposarcoma (subanálisis del NCT05836571 o estudios dedicados)
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones)
- Datos detallados del mecanismo de acción

<!-- review:begin co-lic-20261031-cabozantinib-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Datos detallados del mecanismo de acción / Aclarar la situación regulatoria en Colombia (registro cancelado) y la compatibilidad de la vía de administración" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-cabozantinib-1 -->

---

## Otras Predicciones Relevantes

| Indicación | Puntaje TxGNN | Nivel | Recomendación |
|------|------|------|------|
| Carcinoma renal | 0.9966 | L1 | Proceed with Guardrails (uso ya establecido; respaldado por ensayos de fase 3 como CheckMate 9ER, METEOR y CONTACT-03) |
| Liposarcoma mixoide ovárico, carcinoma renal asociado a neuroblastoma, esclerosis lateral amiotrófica, polimicrogiria parieto-occipital parasagital bilateral, angiolipoma | 0.9962–0.9980 | L5 | Hold (solo predicción computacional, sin evidencia) |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registro cancelado) y la compatibilidad de la vía de administración" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | «Cabozantinib es un inhibidor oral de múltiples cinasas que s…» → «Cabozantinib es un inhibidor oral de múltiples cinasas que s…» | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

