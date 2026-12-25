---
layout: default
title: Insulin Aspart
parent: Solo Predicción del Modelo (L5)
nav_order: 344
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Insulin Aspart: nueva indicación predicha, Ooforitis autoinmune (nivel de evidencia L5). Indicación original: Insulina aspartato"
monitor_inn: "insulin aspart"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy"]
---

# Insulin Aspart
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Insulina Aspart: De Insulina Aspart (uso aprobado en diabetes) a Ooforitis autoinmune
{: .text-alpha }

## Resumen en Una Frase

La insulina aspart es un análogo de insulina de acción rápida, registrado en Colombia bajo el nombre NovoRapid® 100 U/ML, con el texto de indicación "insulina aspartato".
El modelo TxGNN predice su utilidad para la **diabetes mellitus tipo 1**, con **30 ensayos clínicos** y **20 publicaciones** que respaldan esta dirección. Cabe aclarar que se trata de un uso ya establecido y no de un reposicionamiento propiamente dicho.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Insulina aspartato (texto de indicación del registro; no especifica enfermedad) |
| Nueva Indicación Predicha | Diabetes mellitus tipo 1 |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Aspart (traducción no oficial): «La actividad principal de la insulina, incluida NOVOLOG MIX 70/30, es la regulación del metabolismo de la glucosa. La insulina y su análogo reducen la glucemia al estimular la captación periférica de glucosa, especialmente por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "The primary activity of insulin, including NOVOLOG MIX 70/30 is the regulation of glucose metabolism. Insulin and its analog lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85), versión del 2026-05-18; consultado el 2026-11-19). Según la información conocida, la insulina aspart es un análogo de insulina humana de acción rápida que reemplaza la insulina endógena deficiente y reduce la glucosa en sangre mediante la activación del receptor de insulina.

La diabetes tipo 1 se caracteriza por una deficiencia casi absoluta de insulina, por lo que el reemplazo con insulina de acción rápida a la hora de las comidas (dentro de un esquema basal-bolo) es mecanísticamente directo. Por ello, la predicción del modelo coincide con el uso clínico establecido, y no representa una indicación nueva.

Otras indicaciones predichas (por ejemplo, ooforitis autoinmune, opsismodisplasia, síndrome de la persona rígida o lipodistrofias) no tienen evidencia clínica y parecen reflejar asociaciones de red o efectos adversos conocidos. Por ello no se consideran candidatas viables.

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes (con evaluación de relevancia alta, o de fase 3 con aspart como intervención o comparador directo):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00097071](https://clinicaltrials.gov/study/NCT00097071) | Fase 3 | Completado | 299 | Insulina aspart vs. lispro en bombas de infusión en niños y adolescentes con DM1 |
| [NCT02825251](https://clinicaltrials.gov/study/NCT02825251) | Fase 3 | Completado | 472 | Aspart de acción más rápida vs. NovoRapid® por infusión subcutánea continua en adultos con DM1 |
| [NCT00595374](https://clinicaltrials.gov/study/NCT00595374) | Fase 3 | Completado | 114 | Detemir + aspart vs. NPH + aspart en adultos con DM1 (aspart como insulina prandial) |
| [NCT00322257](https://clinicaltrials.gov/study/NCT00322257) | Fase 3 | Terminado | 596 | Insulina inhalada vs. aspart subcutánea, con detemir, en DM1 (eficacia y seguridad pulmonar) |
| [NCT00725036](https://clinicaltrials.gov/study/NCT00725036) | Fase 3 | Completado | 305 | Insulina humana inhalada vs. aspart subcutánea, con NPH, en DM1 (seguridad a 24 meses) |
| [NCT00447382](https://clinicaltrials.gov/study/NCT00447382) | Fase 3 | Completado | 330 | Seguridad de detemir por dos procesos de fabricación con aspart como insulina prandial |
| [NCT01999322](https://clinicaltrials.gov/study/NCT01999322) | Fase 3 | Completado | 37 | Compatibilidad y seguridad de FIAsp y aspart con bomba de infusión en adultos con DM1 |
| [NCT01467323](https://clinicaltrials.gov/study/NCT01467323) | Fase 3 | Completado | 303 | Aspart bifásica 30 vs. insulina humana 30/70 en DM1 y DM2 |
| [NCT01520818](https://clinicaltrials.gov/study/NCT01520818) | Fase 3 | Completado | 666 | Aspart bifásica 50 y 70 vs. insulina humana bifásica 30 en DM1 y DM2 |
| [NCT01486381](https://clinicaltrials.gov/study/NCT01486381) | Fase 3 | Completado | 22 | Extensión abierta de seguridad a largo plazo de aspart bifásica 30 en jóvenes con DM1 |

Se identificaron además otros 20 ensayos de fases 1, 2, 4 y sin fase (farmacocinética, asa cerrada, estudios observacionales), que aportan evidencia complementaria o indirecta.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27362975](https://pubmed.ncbi.nlm.nih.gov/27362975/) | 2016 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Análogos de insulina de acción corta vs. insulina humana regular en adultos con DM1 |
| [23243636](https://pubmed.ncbi.nlm.nih.gov/23243636/) | 2012 | Revisión sistemática | Drugs Today | Análogos de insulina en niños y adolescentes con DM1 |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | ECA | Lancet Diabetes Endocrinol | Degludec vs. detemir, con aspart, en embarazadas con DM1 (ensayo de no inferioridad) |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | ECA | Lancet | Icodec semanal vs. degludec diaria en esquema basal-bolo en DM1 (ONWARDS 6) |
| [40445776](https://pubmed.ncbi.nlm.nih.gov/40445776/) | 2025 | ECA | Diabetes Technol Ther | Asa cerrada completa con aspart rápida en adolescentes con DM1 y HbA1c por encima de la meta |
| [38379002](https://pubmed.ncbi.nlm.nih.gov/38379002/) | 2024 | ECA (FC/FD) | Diabetes Obes Metab | Propiedades farmacocinéticas y farmacodinámicas de icodec semanal en DM1 |
| [25644227](https://pubmed.ncbi.nlm.nih.gov/25644227/) | 2015 | Revisión sistemática y metaanálisis | Pol Arch Med Wewn | Eficacia y seguridad de aspart vs. insulina humana regular en DM1 y DM2 |
| [21333580](https://pubmed.ncbi.nlm.nih.gov/21333580/) | 2011 | Revisión sistemática | Diabetes Metab | Comparación de aspart rápida con insulina humana regular en DM1 y DM2 |
| [12215068](https://pubmed.ncbi.nlm.nih.gov/12215068/) | 2002 | Revisión | Drugs | Aspart logró HbA1c media menor que la insulina humana regular en DM1 |
| [31902063](https://pubmed.ncbi.nlm.nih.gov/31902063/) | 2020 | Revisión narrativa | Diabetes Ther | Estrategias de insulinoterapia en adultos con DM1 |

---

<!-- review:begin co-lt-20261225-insulin_aspart-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Insulin Aspart como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05767255](https://clinicaltrials.gov/study/NCT05767255) | Risk of Hypoglycemia in the Transition From Inpatient to Outpatient Setting. Comparative Study of Basal-bolus Insulin Versus Basal Insulin Plus GLP-1… | Phase 3 | Unknown | 66 | Hospital Universitario San Ignacio | 2022-12-01 – 2023-08-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-insulin_aspart-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19910693 | NOVORAPID® 100 U/ML | SOLUCION INYECTABLE | INSULINA ASPARTATO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-insulin_aspart-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Insulin Aspart los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | NOVO NORDISK A/S | 1 |
| Descripción ATC | INSULINA ASPARTATO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-insulin_aspart-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como referencia general (no proveniente de los datos compilados), la lipodistrofia localizada en los sitios de inyección repetida es un efecto adverso conocido de la insulina inyectada.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Varios ensayos de Fase 3 completados, además de revisiones sistemáticas y ECA recientes, respaldan directamente el uso de insulina aspart en diabetes tipo 1. Sin embargo, faltan los datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-insulin_aspart-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, el único registro sanitario colombiano está cancelado y faltan los datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_aspart-1 -->

**Para avanzar se necesita:**
- Verificar la disponibilidad regulatoria actual en Colombia.
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), lo cual está pendiente.
- Completar los datos del mecanismo de acción desde DrugBank.
- Confirmar que la indicación aprobada especifique la enfermedad (diabetes mellitus) y no solo el nombre del principio activo.
- Descartar las demás indicaciones predichas (rangos 2-10) como líneas de reposicionamiento, salvo diabetes neonatal permanente y agenesia pancreática, que podrían considerarse preguntas de investigación (nivel L4) por su racionalidad mecanística de reemplazo de insulina.

<!-- review:begin co-lic-20261105-insulin_aspart-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la disponibilidad regulatoria actual en Colombia, ya que el registro 19910693 figura como cancelado (consultar el sitio web de INVIMA)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_aspart-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario colombiano está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que el registro 19910693 figura como cancelado (consultar el sitio web de INVIMA)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

