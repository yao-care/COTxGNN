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

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zetia (ezetimibe) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zetia (ezetimibe) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

