---
layout: default
title: Indacaterol
parent: Solo Predicción del Modelo (L5)
nav_order: 341
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Indacaterol: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) (nivel de evidencia L5). Indicación original: Formoterol y mometasona"
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Indacaterol: De Formoterol y Mometasona (combinación respiratoria) a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Indacaterol es un agonista beta-2 adrenérgico de acción ultra-prolongada, cuyo registro sanitario en Colombia lo asocia a una combinación respiratoria (texto registrado: "formoterol y mometasona").
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Formoterol y mometasona (texto del registro sanitario) |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Indacaterol es (traducción no oficial): «Agonista de los receptores adrenérgicos beta-2». Texto original en inglés: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, indacaterol es un agonista beta-2 adrenérgico de acción ultra-prolongada que relaja el músculo liso de las vías respiratorias mediante la vía del receptor beta-2 y el AMPc. Su eficacia en enfermedad obstructiva de las vías aéreas (asma, EPOC) está documentada.

La relación entre la indicación original y la nueva es débil. El NSIAD es causado por variantes de ganancia de función en el gen *AVPR2* (receptor V2 de la vasopresina). Existe un único vínculo especulativo: la agonía beta-2 eleva el AMPc, que también es la señal posterior a la activación del receptor V2. Esta hipótesis **no tiene respaldo en datos**, y no se encontró un vínculo mecanístico establecido.

En conclusión, la predicción se basa únicamente en el modelo y debe considerarse una hipótesis sin confirmar. Puede tratarse de un artefacto del modelo TxGNN (aprendizaje profundo).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-indacaterol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a Novartis Pharma AG y están cancelados, por lo que no hay un producto vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-indacaterol-2 -->

---

<!-- review:begin co-lt-20261225-indacaterol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Indacaterol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01555138](https://clinicaltrials.gov/study/NCT01555138) | Comparison of Indacaterol 150 mcg Once Daily (o.d.) With Salmeterol/Fluticasone Propionate 50 mcg/500 mcg Twice Daily (b.i.d.) | Phase 4 | Completed | 581 | Novartis Investigative Site | 2012-02 – 2014-02 |
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT00393458](https://clinicaltrials.gov/study/NCT00393458) | Efficacy, Safety, and Tolerability of Once Daily Indacaterol in Chronic Obstructive Pulmonary Disease (COPD) Using Formoterol Twice Daily as Active Co… | Phase 3 | Completed | 1732 | Novartis Investigator Site · Novartis | 2006-10 – 2008-07 |
| [NCT00900731](https://clinicaltrials.gov/study/NCT00900731) | A Study to Compare the Lung Effect of Indacaterol and Tiotropium in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 1598 | Novartis Investigator Site | 2009-06 – 2010-03 |
| [NCT00877383](https://clinicaltrials.gov/study/NCT00877383) | Efficacy and Safety of Indacaterol Plus Tiotropium Versus Tiotropium Alone in Patients With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1142 | Novartis Investigative Site · Novartis Investigator Site | 2009-04 – 2010-02 |
| [NCT00846586](https://clinicaltrials.gov/study/NCT00846586) | Efficacy and Safety of Indacaterol Plus Tiotropium Versus Tiotropium Alone in Patients With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1134 | Novartis Investigative Site · Novartis Investigator Site | 2009-03 – 2010-03 |
| [NCT00567996](https://clinicaltrials.gov/study/NCT00567996) | Efficacy and Safety of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) Using Salmeterol as Active Control | Phase 3 | Completed | 1002 | Novartis Investigator site | 2007-11 |
| [NCT01712516](https://clinicaltrials.gov/study/NCT01712516) | A 12-week Treatment, Multi-center, Randomized, Double-blind, Parallel-group, Placebo and Active Controlled Study to Assess the Efficacy, Safety, and T… | Phase 3 | Completed | 1001 | Novartis Investigative Site | 2012-12 – 2014-02 |
| [NCT02892019](https://clinicaltrials.gov/study/NCT02892019) | Efficacy and Safety of Indacaterol Acetate Delivered Via the Concept1 Inhalation Device in Children Greater or Equal to 6 and Less Than 12 Years of Ag… | Phase 2 | Completed | 79 | Novartis Investigative Site | 2017-04-18 – 2019-07-17 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-indacaterol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20064394 | ULTIBRO- BREEZHALER® | CAPSULA DURA | INDACATEROL Y BROMURO DE GLICOPIRRONIO | Vigente |
| 20208413 | ATECTURA® BREEZHALER® 150/160 MCG POLVO PARA INHALACIÓN. CÁPSULA DURA | CAPSULA DURA | FORMOTEROL Y MOMETASONA | Temp. no comerc - Vigente |
| 20209060 | ATECTURA®BREEZHALER®150/80 MCG POLVO PARA INHALACIÓN CÁPSULA DURA | CAPSULA DURA | FORMOTEROL Y MOMETASONA | Temp. no comerc - Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-indacaterol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Indacaterol los datos contienen 3 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | NOVARTISPHARMAA.G. | 1 |
| Descripción ATC | INDACATEROL Y BROMURO DE GLICOPIRRONIO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-indacaterol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto del prospecto): hipertensión, síndrome de QT largo (incluido el familiar), epilepsia, hiperglucemia, deficiencia de potasio, diabetes mellitus, cetoacidosis diabética, paro cardíaco súbito, enfermedad de conducción cardíaca, tirotoxicosis/hipertiroidismo/enfermedad de Graves y enfermedad coronaria.
- **Interacciones farmacológicas** (100 registradas; se listan las principales):
  - *Moderadas*: antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, saxagliptina, albiglutida, canagliflozina, dapagliflozina, clorpropamida), epinefrina, isometepteno, famotidina y claritromicina.
  - *Menores*: corticosteroides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida, beclometasona) y aprepitant.

Se recomienda consultar el prospecto para las advertencias y contraindicaciones oficiales.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación predicha de mayor puntaje (NSIAD) solo cuenta con la predicción del modelo, sin ensayos ni literatura, y sin mecanismo plausible establecido.

<!-- review:begin co-lic-20261105-indacaterol-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La indicación predicha de mayor puntaje (NSIAD) solo cuenta con la predicción del modelo, sin ensayos ni literatura, y sin mecanismo plausible establecido. Además, no hay producto vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-indacaterol-3 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y un análisis mecanístico formal del vínculo entre la agonía beta-2 y la señalización del receptor V2.
- Estudios preclínicos que respalden la hipótesis antes de considerar ensayos clínicos.
- Descargar y analizar el prospecto en INVIMA para completar advertencias y contraindicaciones.

<!-- review:begin co-lic-20261031-indacaterol-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Descargar y analizar el prospecto en INVIMA para completar advertencias y contraindicaciones. / Verificar la disponibilidad regional, dado que solo existen registros cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-indacaterol-1 -->

**Nota sobre otras predicciones:** de las 10 indicaciones predichas, solo la **enfermedad bronquial** (puntaje 0.9918, posición 7) tiene evidencia real: 24 ensayos clínicos (incluidos varios de Fase 3 completados, como NCT02554786 con 2216 participantes) y 20 publicaciones, con nivel L1 y decisión *Proceed with Guardrails*. Sin embargo, esto equivale en gran medida a reconfirmar el uso respiratorio ya conocido y no a un reposicionamiento genuino. Además, muchos ensayos usan combinaciones de dosis fijas, por lo que no se puede aislar el aporte de indacaterol solo. Un ensayo de Fase 3 (NCT04206761) fue retirado con 0 participantes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Verificar la disponibilidad regional, dado que solo existen registros cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a Novartis Pharma AG y están cancelados, por lo que no hay un producto vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay producto vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

