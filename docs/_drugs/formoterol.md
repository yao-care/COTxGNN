---
layout: default
title: Formoterol
parent: Solo Predicción del Modelo (L5)
nav_order: 303
evidence_level: L5
indication_count: 2
monitor_inn: "Formoterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-11-25
description: "Formoterol: nueva indicación predicha, malformación respiratoria (respiratory malformation) (nivel de evidencia L5). Indicación original: FORMOTEROL Y BUDENOSINA"
---

# Formoterol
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

## Formoterol: agonista beta2-adrenérgico de acción prolongada → malformación respiratoria (respiratory malformation)
{: .text-alpha }

## Resumen en Una Frase

Formoterol es un agonista beta2-adrenérgico de acción prolongada que relaja la musculatura lisa bronquial y se utiliza en enfermedades obstructivas de las vías respiratorias como el asma y la EPOC.
El modelo TxGNN predice que podría ser efectivo para **malformación respiratoria (respiratory malformation)**,
pero **no hay ensayos clínicos** y las **9 publicaciones** recuperadas tratan de otras enfermedades (asma, EPOC, enfermedad de vías aéreas pequeñas tras COVID-19, micosis broncopulmonar alérgica), no de malformaciones respiratorias.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FORMOTEROL Y BUDENOSINA; FORMOTEROL +BECLOMETASONA |
| Nueva Indicación Predicha | malformación respiratoria (respiratory malformation) |
| Puntaje de Predicción TxGNN | 0,9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 12) |
| Número de Registros Sanitarios | 12 (vigentes: 12) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Formoterol (traducción no oficial): «El fumarato de formoterol es un agonista de los receptores beta 2 -adrenérgicos de acción prolongada (agonista beta 2 ). El fumarato de formoterol inhalado actúa localmente en el pulmón como broncodilatador. Los estudios in vitro han demostrado que el formoterol tiene una actividad agonista más de 200 veces mayor en los receptores beta 2 que en los receptores beta 1 .» Texto original en inglés: "Formoterol fumarate is a long-acting, beta 2 -adrenergic receptor agonist (beta 2 -agonist). Inhaled formoterol fumarate acts locally in the lung as a bronchodilator. In vitro studies have shown that formoterol has more than 200-fold greater agonist activity at beta 2 -receptors than at beta 1 -receptors." ([DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79), versión del 2025-12-10; consultado el 2026-11-19). Según la información conocida, formoterol es un agonista de los receptores beta2-adrenérgicos (ADRB2) que produce broncodilatación y reduce la obstrucción del flujo aéreo.

Una malformación respiratoria es un defecto estructural congénito. Un broncodilatador no puede corregir ese defecto; en el mejor de los casos podría aliviar de forma sintomática una obstrucción secundaria de la vía aérea. El puntaje alto probablemente refleja la cercanía del fármaco con enfermedades obstructivas de las vías respiratorias en el modelo, más que un vínculo terapéutico genuino.

Por ello, la predicción debe considerarse una hipótesis sin respaldo clínico directo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de las publicaciones recuperadas estudia directamente la malformación respiratoria. Se listan las más cercanas por tema respiratorio.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40840693](https://pubmed.ncbi.nlm.nih.gov/40840693/) | 2026 | ECA (metaanálisis) | J Am Pharm Assoc | Seguridad y eficacia de budesonida/glicopirrolato/formoterol frente a glicopirrolato/formoterol en EPOC |
| [35115339](https://pubmed.ncbi.nlm.nih.gov/35115339/) | 2022 | ECA | Eur Respir J | Budesonida/formoterol repetido frente a salbutamol en asma adulta estable |
| [22541245](https://pubmed.ncbi.nlm.nih.gov/22541245/) | 2012 | ECA | J Allergy Clin Immunol | Seguridad a largo plazo de budesonida/formoterol en pacientes afroamericanos con asma |
| [14738234](https://pubmed.ncbi.nlm.nih.gov/14738234/) | 2004 | ECA | Eur Respir J | Formoterol protege frente a los efectos del factor activador de plaquetas en asma |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Revisión | J Asthma | Revisión de Symbicort en inhalador presurizado para asma persistente |
| [35034195](https://pubmed.ncbi.nlm.nih.gov/35034195/) | 2022 | Cohorte | Eur J Appl Physiol | Respuestas compensatorias a anomalías mecánicas aumentadas en EPOC durante el sueño |
| [37691104](https://pubmed.ncbi.nlm.nih.gov/37691104/) | 2023 | Serie de casos | J Med Case Rep | Enfermedad de vías aéreas pequeñas en síndrome post-COVID-19 |
| [41686546](https://pubmed.ncbi.nlm.nih.gov/41686546/) | 2026 | Reporte de caso | Medicine | Micosis broncopulmonar alérgica por Schizophyllum commune tras cirugía de cáncer de pulmón |

<!-- review:begin co-lt-20261225-formoterol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Formoterol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02224157](https://clinicaltrials.gov/study/NCT02224157) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma | Phase 3 | Completed | 4215 | Research Site | 2014-11-28 – 2017-08-16 |
| [NCT00393458](https://clinicaltrials.gov/study/NCT00393458) | Efficacy, Safety, and Tolerability of Once Daily Indacaterol in Chronic Obstructive Pulmonary Disease (COPD) Using Formoterol Twice Daily as Active Co… | Phase 3 | Completed | 1732 | Novartis Investigator Site · Novartis | 2006-10 – 2008-07 |
| [NCT00419744](https://clinicaltrials.gov/study/NCT00419744) | A Comparison of SYMBICORT® pMDI With Formoterol Turbuhaler® in Subjects With COPD | Phase 3 | Completed | 1200 | Research Site | 2007-01 – 2009-08 |
| [NCT00746330](https://clinicaltrials.gov/study/NCT00746330) | Single Dose Study of the Effect of Formoterol Fumarate in Combination With Mometasone Furoate Inhaled Via a Pressurized Metered Dose Inhaler (pMDI) in… | Phase 2 | Completed | 32 | Novartis Investigative Site | 2008-08 – 2009-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-formoterol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19932996 | AEROVIAL® CÁPSULA DURA PARA ADMINISTRAR POR INHALADOR | CAPSULA DURA | FORMOTEROL Y BUDENOSINA | Vigente |
| 19978720 | BUSTEROL®INHALADOR | SUSPENSION PARA INHALACION | FORMOTEROL Y BUDENOSINA | Vigente |
| 20010948 | FOSTER ®100 MCG / 6 MCGSOLUCIÓN PARA INHALACIÓN | SOLUCION PARA INHALACION | FORMOTEROL +BECLOMETASONA | Vigente |
| 20017162 | SYMBICORT RAPIHALER® 80/4.5 MCG / INHALACIÓN | SUSPENSION PARA INHALACION | FORMOTEROL Y BUDENOSINA | Vigente |
| 20028694 | SYMBICORT RAPIHALER® 160/4.5 MCG/INHALACION | SUSPENSION PARA INHALACION | FORMOTEROL Y BUDENOSINA | Vigente |

Se muestran 5 de 12 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-formoterol-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-formoterol-1 -->

<!-- review:begin co-lf-20261225-formoterol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Formoterol los datos contienen 12 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION PARA INHALACION | 6 |
| Forma farmacéutica | POLVO PARA INHALACION | 2 |
| Forma farmacéutica | AEROSOLES | 2 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Forma farmacéutica | SOLUCION PARA INHALACION | 1 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 2 |
| Titular del registro | GLENMARK PHARMACEUTICALS COLOMBIA S.A.S. | 2 |
| Titular del registro | CIPLA LIMITED | 2 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S. | 1 |
| Titular del registro | CHIESI FAMACEUTICI S.P.A. | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | FORMOTEROL Y BUDENOSINA | 9 |
| Descripción ATC | FORMOTEROL +BECLOMETASONA | 2 |
| Descripción ATC | FORMOTEROL. BROMURO DE GLICOPIRRONIO Y BUDESONIDA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-formoterol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen formoterol en malformaciones respiratorias, y el mecanismo (broncodilatación) no puede corregir un defecto estructural congénito. La predicción se apoya solo en el modelo.

**Para avanzar se necesita:**
- Definir qué tipo de malformación respiratoria se pretende tratar y si existe una obstrucción secundaria que justifique un beneficio sintomático
- Estudios preclínicos o series de casos que evalúen directamente esta población
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto local

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79) |
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

