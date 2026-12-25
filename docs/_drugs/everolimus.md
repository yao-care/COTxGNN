---
layout: default
title: Everolimus
parent: Evidencia Alta (L1-L2)
nav_order: 273
evidence_level: L2
indication_count: 8
monitor_inn: "EVEROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "dermatofibrosarcoma protuberans", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "prostate embryonal rhabdomyosarcoma"]
last_modified_at: 2026-11-24
description: "Everolimus: nueva indicación predicha, liposarcoma (nivel de evidencia L2). Indicación original: EVEROLIMUS"
---

# Everolimus
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **8** 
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

## Everolimus: inhibidor de mTOR → liposarcoma (liposarcoma)
{: .text-alpha }

## Resumen en Una Frase

Everolimus es un inhibidor de la vía mTOR que cuenta con registros sanitarios en Colombia.
El modelo TxGNN predice que podría ser efectivo para **liposarcoma (liposarcoma)**,
con **1 ensayo clínico** de Fase 2 en combinación con ribociclib y **4 publicaciones** relacionadas, ninguna de las cuales evalúa everolimus solo en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | EVEROLIMUS |
| Nueva Indicación Predicha | liposarcoma (liposarcoma) |
| Puntaje de Predicción TxGNN | 0,9988 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 10 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 10) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Everolimus (traducción no oficial): «El everolimus inhibe la activación y la proliferación de los linfocitos T y B estimuladas por antígenos y por interleucinas (IL-2 e IL-15). En las células, el everolimus se une a una proteína citoplasmática, la proteína de unión a FK506-12 (FKBP-12), para formar un complejo inmunosupresor (everolimus: FKBP-12) que se une a la diana de la rapamicina en mamíferos (mTOR), una cinasa reguladora clave, y la inhibe.» Texto original en inglés: "Everolimus inhibits antigenic and interleukin (IL-2 and IL-15) stimulated activation and proliferation of T and B lymphocytes. In cells, everolimus binds to a cytoplasmic protein, the FK506 Binding Protein-12 (FKBP-12), to form an immunosuppressive complex (everolimus: FKBP-12) that binds to and inhibits the mammalian target of rapamycin (mTOR), a key regulatory kinase." ([DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a), versión del 2026-09-16; consultado el 2026-11-19). Por conocimiento general, everolimus inhibe mTORC1, una vía situada aguas abajo de la señalización PI3K/AKT que regula la proliferación celular.

En el liposarcoma desdiferenciado, los tumores suelen presentar amplificación de CDK4/MDM2. Combinar un inhibidor de CDK4/6 (ribociclib) con un inhibidor de mTOR (everolimus) apunta a dos vías proliferativas complementarias, y en modelos tumorales se ha descrito inhibición sinérgica del crecimiento con esta combinación.

Esto da una justificación biológica plausible, pero la señal clínica proviene de un único ensayo de Fase 2 de un solo brazo con una combinación, cuyos resultados no están claramente establecidos en los datos disponibles. No es posible aislar la contribución de everolimus por sí solo.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03114527](https://clinicaltrials.gov/study/NCT03114527) | Fase 2 | Activo, sin reclutar | 48 | Ribociclib + everolimus en liposarcoma desdiferenciado y leiomiosarcoma avanzados tras al menos una terapia sistémica previa; evalúa la actividad antitumoral de la combinación |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37967116](https://pubmed.ncbi.nlm.nih.gov/37967116/) | 2024 | Ensayo clínico Fase 2 | Clinical Cancer Research | Informe del ensayo de ribociclib + everolimus en liposarcoma desdiferenciado y leiomiosarcoma avanzados |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Revisión | Frontiers in Oncology | Modelos PDOX de sarcoma para identificar combinaciones con palbociclib; no específico de everolimus |
| [41991999](https://pubmed.ncbi.nlm.nih.gov/41991999/) | 2026 | Preclínico | Oncogene | El inhibidor de XPO1 KPT-330 afecta la viabilidad del liposarcoma desdiferenciado; no específico de everolimus |
| [29848686](https://pubmed.ncbi.nlm.nih.gov/29848686/) | 2018 | Preclínico | Anticancer Research | Actividad antitumoral de eribulina en combinación con otros agentes; no específico de everolimus |

<!-- review:begin co-lt-20261225-everolimus-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Everolimus como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT04195750](https://clinicaltrials.gov/study/NCT04195750) | A Study of Belzutifan (MK-6482) Versus Everolimus in Participants With Advanced Renal Cell Carcinoma (MK-6482-005) | Phase 3 | Active Not Recruiting | 755 | Fundacion Centro de Investigacion Clinica CIC ( Site 1703) · Administradora Country SA - Clinica del Country ( Site 1701) · Clinica Colsanitas S.A. Sede Clinica Universitaria Colombia ( Site 1702) y 2 centro(s) más | 2020-02-27 – 2026-11-11 |
| [NCT00790036](https://clinicaltrials.gov/study/NCT00790036) | Phase III Study of RAD001 Adjuvant Therapy in Poor Risk Patients With Diffuse Large B-Cell Lymphoma (DLBCL) of RAD001 Versus Matching Placebo After Pa… | Phase 3 | Completed | 742 | Novartis Investigative Site | 2009-07-24 – 2016-06-15 |
| [NCT00622869](https://clinicaltrials.gov/study/NCT00622869) | Efficacy and Safety of Concentration-controlled Everolimus to Eliminate or to Reduce Tacrolimus Compared to Tacrolimus in de Novo Liver Transplant Rec… | Phase 3 | Completed | 719 | Novartis Investigative Site | 2008-01 – 2012-04 |
| [NCT00876395](https://clinicaltrials.gov/study/NCT00876395) | Everolimus in Combination With Trastuzumab and Paclitaxel in the Treatment of HER2 Positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 719 | Novartis Investigative Site | 2009-09-10 – 2017-10-23 |
| [NCT01524783](https://clinicaltrials.gov/study/NCT01524783) | Everolimus Plus Best Supportive Care vs Placebo Plus Best Supportive Care in the Treatment of Patients With Advanced Neuroendocrine Tumors (GI or Lung… | Phase 3 | Completed | 302 | Novartis Investigative Site | 2012-03-30 – 2020-08-07 |
| [NCT01150097](https://clinicaltrials.gov/study/NCT01150097) | Extension Study to Evaluate the Long-term Efficacy and Safety of Everolimus in Liver Transplant Recipients | Phase 3 | Completed | 284 | Novartis Investigative Site | 2010-03-31 – 2013-05-03 |
| [NCT02962414](https://clinicaltrials.gov/study/NCT02962414) | Roll-over Study to Collect and Assess Long-term Safety of Everolimus in Patients With TSC and Refractory Seizures Who Have Completed the EXIST-3 Study… | Phase 3 | Active Not Recruiting | 206 | Novartis Investigative Site | 2017-08-23 – 2027-02-26 |
| [NCT00820911](https://clinicaltrials.gov/study/NCT00820911) | Efficacy and Safety of AEB071 Versus Cyclosporine in de Novo Renal Transplant Recipients | Phase 2 | Completed | 175 | Novartis Investigative Site | 2008-09 – 2012-07 |
| [NCT06428396](https://clinicaltrials.gov/study/NCT06428396) | Study of Belzutifan (MK-6482) Plus Fulvestrant for ER+/HER2- Metastatic Breast Cancer (MK-6482-029/LITESPARK-029) | Phase 2 | Active Not Recruiting | 120 | IMAT S.A.S ( Site 1205) · Oncologos Del Occidente ( Site 1200) · Fundacion Valle del Lili ( Site 1204) | 2024-11-27 – 2028-12-25 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-everolimus-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19946766 | CERTICAN 0.75 MG TABLETAS | TABLETA | EVEROLIMUS | Vigente |
| 19946771 | CERTICAN ® 1 MG TABLETAS | TABLETA | EVEROLIMUS | Vigente |
| 20015207 | AFINITOR® 10 MG TABLETAS | TABLETA | EVEROLIMUS | Vigente |
| 20015216 | AFINITOR® 5 MG TABLETAS | TABLETA | EVEROLIMUS | Vigente |
| 20133286 | SUMIROL 5 MG TABLETAS | TABLETA | EVEROLIMUS | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de mTOR) |
| Riesgo de Mielosupresión | Medio; las relaciones de seguridad registradas incluyen trombocitopenia, neutropenia, leucopenia y anemia |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, glucosa y perfil lipídico |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

<!-- review:begin co-lf-20261225-everolimus-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Everolimus los datos contienen 10 registro(s): 10 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 9 |
| Forma farmacéutica | TABLETA DE LIBERACIÓN MODIFICADA | 1 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 3 |
| Titular del registro | NOVARTISPHARMAA.G. | 2 |
| Titular del registro | DR. REDDY´S LABORATORIES LIMITED | 2 |
| Titular del registro | NOVARTIS PHARMA A.G | 1 |
| Titular del registro | NOVARTIS PHARMA A.G. | 1 |
| Titular del registro | ALKEM LABORATORIES LIMITED | 1 |
| Descripción ATC | EVEROLIMUS | 10 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 10 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-everolimus-1 -->

## Consideraciones de Seguridad

- **Condiciones de riesgo registradas para everolimus** (no provienen del texto del prospecto): insuficiencia hepática, enfermedad renal, trombocitopenia, hiperglucemia, diabetes mellitus, neutropenia, hiperlipidemia, hipertrigliceridemia, anemia, enfermedad pulmonar intersticial, leucopenia, estomatitis, derrame pericárdico e insuficiencia cardíaca congestiva, entre otras.
- **Interacciones farmacológicas** (100 interacciones registradas; ejemplos):
  - Mayores: anfotericina B, aprepitant, dexametasona, claritromicina.
  - Moderadas: metformina, acarbosa, canagliflozina, dapagliflozina, empagliflozina, linagliptina, glimepirida, cimetidina, eliglustat, eluxadolina.
  - Menores: sulfato de zinc.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN muy alto, pero la evidencia clínica se limita a un ensayo de Fase 2 con una combinación (ribociclib + everolimus) aún activo, sin resultados claramente establecidos para everolimus en liposarcoma. Ningún estudio evalúa everolimus solo en esta enfermedad, por lo que el nivel de evidencia debe considerarse L5 en lugar de L2.

**Para avanzar se necesita:**
- Resultados publicados y revisados del ensayo NCT03114527, con análisis de la contribución de everolimus.
- Datos del mecanismo de acción confirmados desde fuentes farmacológicas.
- Advertencias y contraindicaciones del prospecto aprobado en Colombia.
- Plan de monitoreo de seguridad hematológica, metabólica y pulmonar.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 10 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

