---
layout: default
title: Fenofibrato
parent: Solo Predicción del Modelo (L5)
nav_order: 364
evidence_level: L5
indication_count: 1
drugbank_id: DB01039
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Fenofibrato: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Fenofibrato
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

## Fenofibrato: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Fenofibrato es un fármaco comercializado en Colombia que, según la información conocida, actúa como agonista de PPAR-alfa y se usa para modificar los lípidos en sangre.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**, pero **no hay ensayos clínicos** y solo hay **3 publicaciones** de carácter mecanístico o preclínico, ninguna de las cuales estudia esta enfermedad como objeto de tratamiento.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FENOFIBRATO; PRAVASTATINA Y FENOFIBRATO |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fenofibrato (traducción no oficial): «La fracción activa de LIPOFEN es el ácido fenofíbrico. Los efectos farmacológicos del ácido fenofíbrico tanto en animales como en seres humanos se han estudiado mediante la administración oral de fenofibrato. Los efectos modificadores de los lípidos del ácido fenofíbrico observados en la práctica clínica se han explicado in vivo en ratones transgénicos e in vitro en cultivos de hepatocitos humanos por la activación del receptor PPAR alpha.» Texto original en inglés: "The active moiety of LIPOFEN is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Lipofen (fenofibrate) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=78b789b9-854f-46b9-97f3-a48759a6ff89), versión del 2026-11-03; consultado el 2026-12-21). Según la farmacología general, el fenofibrato es un agonista de PPAR-alfa que reduce los triglicéridos y suele elevar el colesterol HDL en humanos. No restaura la actividad de la proteína de transferencia de ésteres de colesterol (CETP).

La deficiencia de CETP es una condición genética que suele caracterizarse por un colesterol HDL muy elevado y partículas HDL grandes. Por ello no se identifica un fundamento terapéutico claro, y el efecto esperado podría incluso ir en sentido contrario. Un estudio en ratones de 2001 vincula el fenofibrato con el agrandamiento de las HDL mediante la inducción de la proteína de transferencia de fosfolípidos. Como los ratones carecen de forma natural de CETP, esto sugiere un posible empeoramiento del fenotipo de HDL, aunque los efectos de PPAR-alfa en ratones pueden no trasladarse a humanos.

El puntaje alto (0,9961) probablemente refleja la cercanía entre nodos del metabolismo de lípidos en el modelo, más que una relación real de tratamiento. Debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Estudio mecanístico (tipo no claro) | Frontiers in Physiology | Analiza la falta de correlación entre el HDL plasmático, la excreción fecal de colesterol y la capacidad de eflujo de colesterol; destaca la importancia de la función del HDL y no solo de su nivel. |
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Preclínico (ratones transgénicos) | Journal of Cardiovascular Pharmacology and Therapeutics | Compara la inhibición de CETP (torcetrapib) con el agonismo de PPAR-alfa (fenofibrato) sobre el perfil lipídico en ratones con apoB100 y CETP humanas. |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Preclínico (ratón) | Journal of Biological Chemistry | El agrandamiento de HDL en ratones tratados con fenofibrato se explica por la inducción del gen de la proteína de transferencia de fosfolípidos. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20024180 | NORTRICOL 200 CAPSULAS | CAPSULA DURA | FENOFIBRATO | Vigente |
| 20057142 | FENOLIP® 200 MG CAPSULA | CAPSULA DURA | FENOFIBRATO | Vigente |
| 20114242 | PRAVAFEN® CAPSULAS | CAPSULA DURA | PRAVASTATINA Y FENOFIBRATO | Vigente |
| 20018001 | FENOFIB ® 200 MG | CAPSULA DURA | FENOFIBRATO | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-fenofibrato-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Fenofibrato los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 4 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Titular del registro | ALTADIS FARMACEUTICA S.A.S. | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Descripción ATC | FENOFIBRATO | 3 |
| Descripción ATC | PRAVASTATINA Y FENOFIBRATO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-fenofibrato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen directamente esta enfermedad, y el fundamento mecanístico es débil e incluso podría ser contrario al efecto buscado. El puntaje alto del modelo no basta por sí solo para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco desde una fuente farmacológica confiable
- Revisión del prospecto de INVIMA para advertencias y contraindicaciones
- Estudios que evalúen el efecto del fenofibrato sobre el fenotipo de HDL en la deficiencia de CETP en humanos
- Evaluación de si la predicción tiene sentido clínico, dado el posible efecto en dirección contraria

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lipofen (fenofibrate) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=78b789b9-854f-46b9-97f3-a48759a6ff89) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

