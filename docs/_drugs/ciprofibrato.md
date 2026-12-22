---
layout: default
title: Ciprofibrato
parent: Solo Predicción del Modelo (L5)
nav_order: 189
evidence_level: L5
indication_count: 2
drugbank_id: DB09064
monitor_inn: "Ciprofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "fibroma of prostate"]
last_modified_at: 2026-12-22
description: "Ciprofibrato: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Ciprofibrato
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Ciprofibrato: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Ciprofibrato es un fármaco de la clase de los fibratos, comercializado en Colombia en tabletas de 100 mg.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**,
aunque actualmente no hay ensayos clínicos registrados y solo se encontró **1 publicación**, de estudio preclínico en ratones, que no estudia directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CIPROFIBRATO |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Ciprofibrato es (traducción no oficial): «Agonista del receptor alfa activado por proliferadores de peroxisomas». Texto original en inglés: "Peroxisome proliferator-activated receptor alpha agonist" ([ChEMBL CHEMBL557555 (ciprofibrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL557555), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, el ciprofibrato pertenece a la clase de los fibratos, que actúan como agonistas del receptor PPAR-alfa y modulan el metabolismo de los lípidos.

La única publicación disponible es un estudio en ratones deficientes en apolipoproteína E, en el que el ciprofibrato agravó la hipercolesterolemia al interferir con mecanismos de eliminación de remanentes de lipoproteínas. Este trabajo muestra que el fármaco actúa sobre el metabolismo lipoproteico, pero no estudia la deficiencia de la proteína de transferencia de ésteres de colesterol, por lo que no es evidencia directa de eficacia.

Por lo tanto, la plausibilidad se basa solo en una conexión general con el metabolismo de lípidos y en el puntaje del modelo. La relación mecanística específica con esta enfermedad no está establecida y requiere análisis adicional.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14570884](https://pubmed.ncbi.nlm.nih.gov/14570884/) | 2003 | Estudio preclínico (ratones) | The Journal of Biological Chemistry | En ratones deficientes en apoE, el ciprofibrato agravó la hipercolesterolemia; la sobreexpresión de SR-BI mediante vector adenoviral revirtió este efecto. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19986691 | CIPROFIBRATO 100 MG TABLETAS | TABLETA | CIPROFIBRATO | Vigente |
| 20010476 | GIABRI® 100 MG TABLETAS | TABLETA | CIPROFIBRATO | Vigente |
| 20013191 | FIBROLIP® 100 MG TABLETAS | TABLETA | CIPROFIBRATO | Vigente |
| 20028347 | CIPROFIBRATO TABLETAS X 100 MG | TABLETA | CIPROFIBRATO | Vigente |
| 20034210 | CIPROFIBRATO100 MG | TABLETA | CIPROFIBRATO | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo; no hay ensayos clínicos ni estudios que evalúen directamente esta enfermedad, y el único estudio preclínico disponible muestra un efecto desfavorable sobre la hipercolesterolemia en un modelo animal distinto.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del ciprofibrato y su relación con la función de la proteína de transferencia de ésteres de colesterol
- Estudios preclínicos o clínicos que evalúen directamente esta enfermedad
- Advertencias, contraindicaciones e interacciones del prospecto de INVIMA para el análisis de seguridad

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL557555 (ciprofibrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL557555) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL557555 (ciprofibrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL557555) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

