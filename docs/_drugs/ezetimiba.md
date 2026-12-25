---
layout: default
title: Ezetimiba
parent: Solo Predicción del Modelo (L5)
nav_order: 355
evidence_level: L5
indication_count: 1
drugbank_id: DB00973
monitor_inn: "Ezetimibe"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-23
description: "Ezetimiba: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Ezetimiba
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Ezetimiba: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Ezetimiba es un fármaco hipolipemiante que actúa reduciendo la absorción intestinal de colesterol y que se comercializa en Colombia, solo y en combinación con estatinas.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**, pero **no hay ensayos clínicos** y solo hay **2 publicaciones** (una revisión general y un estudio preclínico en animales) que no estudian directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | EZETIMIBE; SIMVASTATIN Y EZETIMIBE; SIMVASTATINA COMBINACIONES PAQUETES; ATORVASTATINA Y EZETIMIBE; ROSUVASTATINA Y EZETIMIBA |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9909 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ezetimiba (traducción no oficial): «La ezetimiba reduce el colesterol en sangre al inhibir la absorción del colesterol en el intestino delgado. Se ha demostrado que la diana molecular de la ezetimiba es el transportador de esteroles Niemann-Pick C1-Like 1 (NPC1L1), que participa en la captación intestinal del colesterol y de los fitoesteroles.» Texto original en inglés: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: Zetia (ezetimibe) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb), versión del 2026-11-16; consultado el 2026-12-21). Según el conocimiento general, ezetimiba inhibe la proteína NPC1L1 en el intestino y con ello disminuye la absorción de colesterol, lo que reduce principalmente el colesterol LDL (LDL-C).

La deficiencia de la proteína de transferencia de ésteres de colesterol (CETP) es un trastorno genético del remodelado de lipoproteínas, caracterizado sobre todo por un aumento marcado del colesterol HDL. Ezetimiba no restablece la actividad de CETP ni corrige directamente este defecto, por lo que el vínculo mecanístico es **débil**.

El puntaje alto del modelo (0.9909) probablemente refleja la cercanía entre nodos del metabolismo lipídico más que una relación terapéutica real. Un eventual uso tendría más sentido para tratar un LDL-C elevado o el riesgo cardiovascular aterosclerótico coexistente que la deficiencia de CETP en sí.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Revisión | European Heart Journal | Panorama de las dianas de los tratamientos hipolipemiantes (LDL-C, triglicéridos, apoB y lipoproteína(a)) y su relevancia para el riesgo cardiovascular residual |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Preclínico (modelo animal) | International Journal of Molecular Sciences | Hámster con deficiencia heterocigota de Ldlr como modelo para evaluar un anticuerpo anti-PCSK9 en hiperlipidemia y aterosclerosis |

Ninguna de las dos publicaciones estudia directamente la deficiencia de CETP con ezetimiba.

<!-- review:begin co-lt-20261225-ezetimiba-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ezetimiba como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT05763875](https://clinicaltrials.gov/study/NCT05763875) | Efficacy and Safety of Inclisiran as Monotherapy in Patients With Primary Hypercholesterolemia Not Receiving Lipid-lowering Therapy. | Phase 3 | Completed | 350 | Novartis Investigative Site | 2023-03-15 – 2024-06-20 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ezetimiba-1 -->

## Información de Mercado en Colombia

La lista siguiente puede ser parcial, ya que existen al menos 20 registros sanitarios.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19936459 | ZETIA® TABLETAS. | TABLETA | EZETIMIBE | Vigente |
| 19951296 | VYTORIN ® 10/10MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19951298 | VYTORIN ® 10/20 MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19951299 | VYTORIN ® 10/40 MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19974991 | TIAZOMET S® | TABLETA RECUBIERTA | SIMVASTATINA COMBINACIONES PAQUETES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-ezetimiba-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ezetimiba los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 8 |
| Forma farmacéutica | TABLETA | 6 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 2 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 5 |
| Titular del registro | ORGANON LLC | 3 |
| Titular del registro | LABORATORIOS MK S.A.S. | 2 |
| Titular del registro | FARMACEUTICA PARAGUAYA S.A | 2 |
| Titular del registro | COLOMBIANA DE SUMINISTROS MEDICOS HOSPITALARIOS LTDA - COLMED LTDA | 2 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 2 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | SIMVASTATIN Y EZETIMIBE | 5 |
| Descripción ATC | SIMVASTATINA COMBINACIONES PAQUETES | 4 |
| Descripción ATC | ATORVASTATINA Y EZETIMIBE | 4 |
| Descripción ATC | ROSUVASTATINA Y EZETIMIBA | 4 |
| Descripción ATC | otros 1 valor(es) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ezetimiba-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo: no hay ensayos clínicos ni estudios que analicen directamente la deficiencia de CETP, y el vínculo mecanístico con ezetimiba es débil. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA para completar el análisis de seguridad
- Estudios clínicos u observacionales que evalúen ezetimiba en pacientes con deficiencia de CETP
- Definir si el interés real es el LDL-C elevado o el riesgo cardiovascular coexistente en estos pacientes

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zetia (ezetimibe) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zetia (ezetimibe) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

