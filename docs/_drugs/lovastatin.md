---
layout: default
title: Lovastatin
parent: Solo Predicción del Modelo (L5)
nav_order: 414
evidence_level: L5
indication_count: 1
monitor_inn: "Lovastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-25
description: "Lovastatin: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (nivel de evidencia L5). Indicación original: Lovastatina"
---

# Lovastatin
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

## Lovastatina: De Hipercolesterolemia a Deficiencia de la Proteína de Transferencia de Ésteres de Colesterol
{: .text-alpha }

## Resumen en Una Frase

Lovastatina es una estatina con registro sanitario vigente en Colombia en tabletas orales; según la información farmacológica compilada, se utiliza en hipercolesterolemia y dislipidemia mixta. El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (CETP)**, pero **no hay ensayos clínicos** y solo hay **1 publicación preclínica** que no estudia directamente esta enfermedad, por lo que la predicción carece de respaldo clínico.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Lovastatina (el texto del registro sanitario solo indica el nombre del principio activo, sin indicación detallada) |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lovastatin (traducción no oficial): «El mecanismo del efecto reductor del LDL de la lovastatina puede implicar tanto la reducción de la concentración de VLDL-C como la inducción del receptor de LDL, lo que conduce a una menor producción y/o un mayor catabolismo del LDL-C. La apolipoproteína B también disminuye durante el tratamiento con lovastatina. La lovastatina es un inhibidor específico de la HMG-CoA reductasa, la enzima que cataliza la conversión de HMG-CoA en mevalonato.» Texto original en inglés: "The mechanism of the LDL-lowering effect of lovastatin may involve both reduction of VLDL-C concentration, and induction of the LDL receptor, leading to reduced production and/or increased catabolism of LDL-C. Apolipoprotein B also falls during treatment with lovastatin. Lovastatin is a specific inhibitor of HMG-CoA reductase, the enzyme which catalyzes the conversion of HMG-CoA to mevalonate." ([DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34), versión del 2026-11-13; consultado el 2026-11-19). Según la información farmacológica compilada, lovastatina inhibe la enzima HMG-CoA reductasa (HMGCR) y también aparece asociada al receptor X de pregnano (NR1I2). Reduce el colesterol LDL y se utiliza en hipercolesterolemia y dislipidemia mixta.

La deficiencia de CETP es una condición genética que eleva el colesterol HDL y altera la remodelación de lipoproteínas. Existe un vínculo plausible por compartir vías del metabolismo lipídico, pero es **indirecto**. No se conoce que las estatinas traten esta deficiencia, que tiene un fenotipo en gran medida benigno o de alteración lipídica.

El puntaje alto de TxGNN (0.9942) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; es una predicción computacional, no evidencia clínica. Dado que falta el dato del mecanismo original, el razonamiento mecanístico no puede validarse contra la fuente.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [19965609](https://pubmed.ncbi.nlm.nih.gov/19965609/) | 2010 | Preclínico (modelo animal) | Journal of Lipid Research | La eliminación dirigida de StARD4, una proteína de transferencia de lípidos, produce una reducción modesta de peso y alteraciones menores del metabolismo lipídico en ratones. No estudia lovastatina ni la deficiencia de CETP. |

<!-- review:begin co-lt-20261225-lovastatin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Lovastatin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00721305](https://clinicaltrials.gov/study/NCT00721305) | Lovastatin: Immunomodulatory Value Evaluation | Phase 2 | Completed | 112 | Group of Immunovirology, Research Universitary Center, University of Antioquia | 2008-08 – 2011-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-lovastatin-1 -->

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

<!-- review:begin co-lic-20261124b-lovastatin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista puede estar incompleta (se indican al menos 2 registros)." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-lovastatin-1 -->

<!-- review:begin co-lf-20261225-lovastatin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Lovastatin los datos contienen 7 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 5 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 1 |
| Titular del registro | COOPERATIVA NACIONAL DE DROGUISTAS DETALLISTAS - COOPIDROGAS | 1 |
| Titular del registro | TECNOQUIMICAS S.A. (PLANTA YUMBO) | 1 |
| Titular del registro | PENTACOOP S.A. | 1 |
| Descripción ATC | LOVASTATINA | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-lovastatin-1 -->

## Consideraciones de Seguridad

- **Relaciones de contraindicación registradas en el grafo de conocimiento** (no provienen del texto del prospecto): enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, hiperglucemia, úlcera péptica, miopatía y enfermedades musculares, rabdomiólisis, diabetes mellitus, cetoacidosis diabética, trastornos hipotensivos, gota, abuso o dependencia de sustancias, trastornos de la coagulación, síndrome coronario agudo, enfermedad coronaria, infarto de miocardio, trombosis coronaria, hemoglobinopatía, lesiones, hipofosfatemia, fascitis nodular y parálisis periódica familiar. Deben verificarse contra el prospecto oficial.
- **Interacciones farmacológicas**: la consulta se completó, pero solo devolvió relaciones farmacológicas con dianas (HMG-CoA reductasa y receptor X de pregnano), no interacciones clínicas con otros medicamentos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica (nivel L5). No hay ensayos clínicos ni estudios que evalúen lovastatina en la deficiencia de CETP, y el vínculo mecanístico es indirecto. Además, esta condición no se considera una enfermedad que requiera tratamiento hipolipemiante.

**Para avanzar se necesita:**
- Establecer si la deficiencia de CETP constituye una necesidad clínica que justifique tratamiento
- Estudios preclínicos o de mecanismo que evalúen directamente lovastatina en este contexto
- Datos del mecanismo de acción de la fuente original
- Prospecto oficial de INVIMA con advertencias y contraindicaciones
- Texto de indicación aprobada de los registros sanitarios, que solo muestran el nombre del principio activo
- Perfil de seguridad, en especial riesgos musculares y hepáticos, para esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34) |
| 2026-11-24 | Eliminado: "La lista puede estar incompleta (se indican al menos 2 registros)." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

