---
layout: default
title: Trastuzumab
parent: Solo Predicción del Modelo (L5)
nav_order: 637
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: nueva indicación predicha, Malignant cutaneous granular cell skin tumor (nivel de evidencia L5). Indicación original: PERTUZUMAB Y TRASTUZUMAB"
---

# Trastuzumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## Resumen en Una Frase

Trastuzumab es un anticuerpo monoclonal.
El modelo TxGNN predice que podría ser efectivo para el **subtipo de carcinoma de mama tipo normal (normal breast-like)**, pero solo hay **1 ensayo clínico** (aún sin reclutar, y de otro fármaco) y **1 publicación** (sobre morfología de otro subtipo) relacionados, por lo que la evidencia directa es prácticamente nula.

<!-- review:begin co-lic-20261105-trastuzumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Trastuzumab es un anticuerpo monoclonal que en Colombia contó con registros sanitarios para presentaciones de trastuzumab solo y en combinación con pertuzumab." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trastuzumab-2 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PERTUZUMAB Y TRASTUZUMAB; TRASTUZUMAB |
| Nueva Indicación Predicha | Malignant cutaneous granular cell skin tumor |
| Puntaje de Predicción TxGNN | 0.9948 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 13) |
| Número de Registros Sanitarios | 13 (vigentes: 12) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trastuzumab (traducción no oficial): «El protooncogén HER2 (o c-erbB2) codifica una proteína receptora transmembrana de 185 kDa, que está relacionada estructuralmente con el receptor del factor de crecimiento epidérmico. Se ha demostrado, tanto en ensayos in vitro como en animales, que los productos de trastuzumab inhiben la proliferación de células tumorales humanas que sobreexpresan HER2.» Texto original en inglés: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), versión del 2026-06-26; consultado el 2026-11-19). Según la información conocida, trastuzumab es un anticuerpo dirigido contra el receptor HER2. Su eficacia en cáncer de mama HER2 positivo está bien establecida, y mecanísticamente podría ser aplicable a otros tumores de mama solo si estos dependen de HER2.

La relación con la nueva indicación es débil. El beneficio de trastuzumab depende del estado de HER2, no del subtipo molecular intrínseco. El subtipo "normal-like" es mayormente HER2 negativo y no es un grupo reconocido como sensible a trastuzumab. Por eso la predicción del modelo, aunque con puntaje alto, no cuenta con un respaldo mecanístico claro.

La evidencia disponible es solo indirecta. El único ensayo evalúa trastuzumab rezetecán (un conjugado anticuerpo-fármaco distinto) en cáncer de mama triple negativo, y el único artículo describe características morfológicas del subtipo basal-like.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT07669610](https://clinicaltrials.gov/study/NCT07669610) | Fase 3 | Aún no reclutando | 140 | Trastuzumab rezetecán con o sin bevacizumab como tratamiento de 1.ª a 3.ª línea en cáncer de mama triple negativo subtipo basal-like inmunosuprimido. Evalúa otro fármaco y no aporta datos de eficacia de trastuzumab ni del subtipo normal-like. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [19466513](https://pubmed.ncbi.nlm.nih.gov/19466513/) | 2009 | Cohorte | Breast Cancer (Tokyo) | Describe las características morfológicas y citopatológicas del carcinoma de mama subtipo basal-like, de curso agresivo y mal pronóstico. No evalúa trastuzumab ni el subtipo normal-like. |

---

<!-- review:begin co-lt-20261225-trastuzumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Trastuzumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Fundacion Cardioinfantil · Inst. Nacional de Cancerologia · Hospital Pablo Tobon Uribe y 1 centro(s) más | 2011-11-08 – 2024-11-28 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Oncomedica S.A. | 2014-01-31 – 2021-06-04 |
| [NCT01772472](https://clinicaltrials.gov/study/NCT01772472) | A Study of Trastuzumab Emtansine Versus Trastuzumab as Adjuvant Therapy in Patients With HER2-Positive Breast Cancer Who Have Residual Tumor in the Br… | Phase 3 | Completed | 1486 | Clinica del Country · Hospital Pablo Tobon Uribe · Oncomedica S.A. | 2013-04-03 – 2024-05-23 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Clinica del Country · Instituto Colombiano Para El Avance De La Medicina: Icamedic · Centro Medico Imbanaco y 1 centro(s) más | 2010-07-31 – 2016-09-16 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Promotora Médica Las Américas S.A. ( Site 0503) · FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 0502) · Instituto Nacional De Cancerologia ( Site 0504) y 2 centro(s) más | 2025-07-21 – 2033-07-14 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Bogotá · Montería | 2009-02 – 2015-09 |
| [NCT00876395](https://clinicaltrials.gov/study/NCT00876395) | Everolimus in Combination With Trastuzumab and Paclitaxel in the Treatment of HER2 Positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 719 | Novartis Investigative Site | 2009-09-10 – 2017-10-23 |
| [NCT00950300](https://clinicaltrials.gov/study/NCT00950300) | A Study to Compare Subcutaneous (SC) Versus Intravenous (IV) Administration of Herceptin (Trastuzumab) in Women With Human Epidermal Growth Factor Rec… | Phase 3 | Completed | 596 | Hospital Universitario San Ignacio · Grupo Salud Coop · Oncólogos de Occidente | 2009-10-16 – 2017-01-24 |
| [NCT04740918](https://clinicaltrials.gov/study/NCT04740918) | A Study of Trastuzumab Emtansine in Combination With Atezolizumab or Placebo as a Treatment for Participants With Human Epidermal Growth Factor 2 (HER… | Phase 3 | Terminated | 96 | Clinica Vida · Oncomedica S.A. | 2021-06-07 – 2024-06-19 |
| [NCT03498521](https://clinicaltrials.gov/study/NCT03498521) | A Phase II Randomized Study Comparing the Efficacy and Safety of Targeted Therapy or Cancer Immunotherapy Versus Platinum-Based Chemotherapy in Patien… | Phase 2 | Completed | 529 | Clinica del Country · Inst. Nacional de Cancerologia · Oncomedica S.A. | 2018-07-10 – 2024-11-07 |
| [NCT00826267](https://clinicaltrials.gov/study/NCT00826267) | 6 Weeks Treatment of Locally Advanced Breast Cancer With BIBW 2992 (Afatinib) or Lapatinib or Trastuzumab | Phase 2 | Completed | 29 | 1200.44.14002 Boehringer Ingelheim Investigational Site · 1200.44.14001 Boehringer Ingelheim Investigational Site | 2009-01 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 11 registros; la tabla muestra 11, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-trastuzumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19903070 | HERCEPTIN ® POLVO LIOFILIZADO PARA INFUSION 440 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRASTUZUMAB | Vigente |
| 20055046 | HERCEPTIN® SOLUCION INYECTABLE 600MG/5ML | SOLUCION INYECTABLE | TRASTUZUMAB | Vigente |
| 20130360 | HERTICAD® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRASTUZUMAB | Vigente |
| 20142329 | OGIVRI® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRASTUZUMAB | Vigente |
| 20143846 | BISINTEX | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRASTUZUMAB | Vigente |

Se muestran 5 de 13 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (anticuerpo monoclonal anti-HER2) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Función cardíaca (fracción de eyección del ventrículo izquierdo, LVEF); además, consultar el prospecto para hemograma y función hepática y renal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-trastuzumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trastuzumab los datos contienen 13 registro(s): 12 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 8 |
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | POLVO PARA SOLUCIÓN INYECTABLE | 1 |
| Titular del registro | CELLTRION INC | 2 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 2 |
| Titular del registro | F. HOFFMANN-LA ROCHE LTD. BASILEA - SUIZA | 1 |
| Titular del registro | F.HOFFMANN- LA ROCHE | 1 |
| Titular del registro | ANABION PHARMACEUTICAL COLOMBIA S.A.S. | 1 |
| Titular del registro | BIOSIMILARS NEWCO LIMITED | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | TRASTUZUMAB | 10 |
| Descripción ATC | PERTUZUMAB Y TRASTUZUMAB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trastuzumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 94 interacciones; entre las más relevantes (se muestran 20):
  - **Mayores**: deferiprona, samario (153Sm) lexidronam, adalimumab y baricitinib.
  - **Moderadas**: warfarina, dicumarol, paclitaxel, zidovudina, cloranfenicol, azatioprina, alemtuzumab, anakinra, canakinumab, alefacept, palifermina, roflumilast, cloruro de estroncio Sr-89 y algunas vacunas (toxoide tetánico, ántrax).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El respaldo para este subtipo es solo indirecto: un ensayo sin iniciar sobre otro fármaco y un artículo morfológico sobre otro subtipo. Además, el subtipo normal-like es mayormente HER2 negativo, por lo que no hay una base mecanística sólida.

<!-- review:begin co-lic-20261105-trastuzumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el subtipo normal-like es mayormente HER2 negativo, por lo que no hay una base mecanística sólida. Los registros sanitarios locales están todos cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trastuzumab-1 -->

**Para avanzar se necesita:**
- Demostrar con datos que existe una fracción HER2 positiva dentro del subtipo normal-like; sin esto, no hay base para avanzar.
- Datos detallados del mecanismo de acción.
- Verificar el estado actual de los registros sanitarios y la disponibilidad real del producto en Colombia.
- Revisar el prospecto de INVIMA para advertencias y contraindicaciones, que no estaban disponibles en los datos compilados.
- Tener en cuenta que otras predicciones del mismo fármaco, como el cáncer de mama HER2 positivo con receptor de progesterona positivo o negativo, tienen mucha más evidencia (incluido un ensayo de Fase 3 completado, NCT01275677). Sin embargo, corresponden en gran parte a un uso ya establecido y no a un reposicionamiento nuevo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los registros sanitarios locales están todos cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "que en Colombia contó con registros sanitarios para presentaciones de trastuzumab solo y en combinación con pertuzumab" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 11 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

