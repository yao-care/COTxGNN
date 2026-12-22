---
layout: default
title: Lovastatina
parent: Solo Predicción del Modelo (L5)
nav_order: 530
evidence_level: L5
indication_count: 1
drugbank_id: DB00227
monitor_inn: "Lovastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Lovastatina: nueva indicación predicha, Deficiencia de proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Lovastatina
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

## Lovastatina: Deficiencia de proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Lovastatina es un fármaco oral de la clase de las estatinas, con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**,
pero actualmente no hay ensayos clínicos registrados y solo se encontró **1 publicación**, que no estudia directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LOVASTATINA |
| Nueva Indicación Predicha | Deficiencia de proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lovastatina (traducción no oficial): «El mecanismo del efecto reductor del LDL de la lovastatina puede implicar tanto la reducción de la concentración de VLDL-C como la inducción del receptor de LDL, lo que conduce a una menor producción y/o un mayor catabolismo del LDL-C. La apolipoproteína B también disminuye durante el tratamiento con lovastatina. La lovastatina es un inhibidor específico de la HMG-CoA reductasa, la enzima que cataliza la conversión de HMG-CoA en mevalonato.» Texto original en inglés: "The mechanism of the LDL-lowering effect of lovastatin may involve both reduction of VLDL-C concentration, and induction of the LDL receptor, leading to reduced production and/or increased catabolism of LDL-C. Apolipoprotein B also falls during treatment with lovastatin. Lovastatin is a specific inhibitor of HMG-CoA reductase, the enzyme which catalyzes the conversion of HMG-CoA to mevalonate." ([DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34), versión del 2026-11-13; consultado el 2026-12-21). Según la información conocida, lovastatina pertenece a la clase de las estatinas, que reducen el colesterol al inhibir la enzima HMG-CoA reductasa, y es un fármaco de uso oral y larga trayectoria en el control de lípidos.

La deficiencia de la proteína de transferencia de ésteres de colesterol es un trastorno del metabolismo de las lipoproteínas. Mecanísticamente, un fármaco que modifica el metabolismo del colesterol podría tener alguna relación con esta condición, pero este vínculo es una hipótesis del modelo y no cuenta con respaldo directo en los datos compilados.

La única publicación recuperada (sobre la proteína StARD4 y el metabolismo lipídico en modelos animales) trata de una proteína de transporte de lípidos distinta y no estudia esta enfermedad ni la lovastatina. Por ello, la predicción se mantiene como una señal computacional sin confirmación experimental o clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [19965609](https://pubmed.ncbi.nlm.nih.gov/19965609/) | 2010 | Estudio preclínico | Journal of lipid research | Describe que la eliminación dirigida de StARD4, proteína de transferencia de lípidos, produce una reducción modesta de peso y alteraciones menores del metabolismo lipídico. No estudia la enfermedad predicha ni la lovastatina. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1981959 | LOVASTATINA 20 MG TABLETAS | TABLETA | LOVASTATINA | Vigente |
| 19927064 | LOVASTATINA TABLETAS 20 MG | TABLETA | LOVASTATINA | Vigente |
| 19978741 | LOSTIN® 20 MG | TABLETA | LOVASTATINA | Vigente |
| 38340 | LOVASTATINA 20 MG TABLETAS | TABLETA | LOVASTATINA | Vigente |
| 20004908 | LOVASTATINA20 MG TABLETAS | TABLETA | LOVASTATINA | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (0,9942), sin ensayos clínicos ni estudios que analicen directamente esta enfermedad, por lo que el nivel de evidencia es L5. Además, no se dispone de datos de seguridad ni de mecanismo de acción.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de INVIMA para obtener advertencias y contraindicaciones.
- Obtener los datos del mecanismo de acción desde DrugBank.
- Revisión de literatura específica sobre estatinas y la deficiencia de proteína de transferencia de ésteres de colesterol.
- Estudios preclínicos o clínicos que evalúen directamente la lovastatina en esta condición.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

