---
layout: default
title: Atezolizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 72
evidence_level: L5
indication_count: 6
monitor_inn: "ATEZOLIZUMAB"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-25
description: "Atezolizumab: nueva indicación predicha, Adenocarcinoma del ligamento uterino (nivel de evidencia L5). Indicación original: No especificada: el texto del registro solo indica \"ATEZOLIZUMAB\""
---

# Atezolizumab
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

## Atezolizumab: De la indicación registrada (sin detalle) a adenocarcinoma del ligamento uterino
{: .text-alpha }

## Resumen en Una Frase

Atezolizumab es un anticuerpo monoclonal dirigido contra PD-L1 (ligando de muerte programada 1), comercializado en Colombia como TECENTRIQ®. El texto de su registro sanitario solo repite el nombre del principio activo, sin detallar la indicación.
El modelo TxGNN predice que podría ser efectivo para el **adenocarcinoma del ligamento uterino**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada: el texto del registro solo indica "ATEZOLIZUMAB" |
| Nueva Indicación Predicha | Adenocarcinoma del ligamento uterino |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Atezolizumab (traducción no oficial): «PD L1 puede expresarse en las células tumorales o en las células inmunitarias que infiltran el tumor, o en ambas, y puede contribuir a la inhibición de la respuesta inmunitaria antitumoral en el microentorno tumoral. La unión de PD L1 a los receptores PD 1 y B7.1 presentes en los linfocitos T y en las células presentadoras de antígenos suprime la actividad citotóxica de los linfocitos T, la proliferación de los linfocitos T y la producción de citocinas. […] Atezolizumab es un anticuerpo monoclonal que se une a PD L1 y bloquea sus interacciones con los receptores PD 1 y B7.1.» Texto original en inglés: "PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors." ([DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee), versión del 2026-10-13; consultado el 2026-11-19). Según lo conocido, atezolizumab bloquea la proteína PD-L1 y con ello puede restablecer la actividad antitumoral de los linfocitos T. Se trata de un enfoque de inmunoterapia contra el cáncer.

La relación con la nueva indicación es solo especulativa. Un posible vínculo sería el bloqueo de PD-L1 en adenocarcinomas ginecológicos, pero no hay ningún dato directo que lo sustente: no se recuperaron ensayos clínicos ni literatura sobre esta enfermedad. El puntaje alto del modelo (0.9993) es solo una predicción computacional y no sustituye la evidencia clínica.

Como referencia, otras predicciones del mismo análisis, como el carcinoma endocervical, sí cuentan con ensayos clínicos: un ensayo de Fase 2 con bevacizumab (n=11) y uno de Fase 1 con quimiorradioterapia (n=40). Ninguno de ellos estudia el adenocarcinoma del ligamento uterino, por lo que no elevan el nivel de evidencia de esta indicación.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-atezolizumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Atezolizumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03285763](https://clinicaltrials.gov/study/NCT03285763) | A Study of Atezolizumab (Tecentriq) to Investigate Long-term Safety and Efficacy in Previously-treated Participants With Locally Advanced or Metastati… | Phase 4 | Completed | 619 | Organizacion Sanitas Internacional | 2017-10-25 – 2022-04-07 |
| [NCT02928406](https://clinicaltrials.gov/study/NCT02928406) | A Study of Atezolizumab in Locally Advanced or Metastatic Urothelial or Non-Urothelial Carcinoma of the Urinary Tract | Phase 3 | Completed | 1004 | Clinica del Country | 2016-11-30 – 2022-12-12 |
| [NCT02425891](https://clinicaltrials.gov/study/NCT02425891) | A Study of Atezolizumab in Combination With Nab-Paclitaxel Compared With Placebo With Nab-Paclitaxel for Participants With Previously Untreated Metast… | Phase 3 | Completed | 902 | Clinica del Country · Oncomedica S.A. | 2015-06-23 – 2021-08-31 |
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #130 | 2018-06-10 – 2026-07-31 |
| [NCT04660344](https://clinicaltrials.gov/study/NCT04660344) | A Study of Atezolizumab Versus Placebo as Adjuvant Therapy in Participants With High-risk Muscle-invasive Bladder Cancer (MIBC) Who Are ctDNA Positive… | Phase 3 | Completed | 761 | Clinica del Country · Instituto Cancerología Medellin · Oncomedica S.A. | 2021-05-03 – 2026-10-01 |
| [NCT03191786](https://clinicaltrials.gov/study/NCT03191786) | A Study of Atezolizumab Compared With a Single-Agent Chemotherapy in Treatment Naïve Participants With Locally Advanced or Recurrent or Metastatic Non… | Phase 3 | Completed | 453 | Fundacion Cardioinfantil · Fundación Centro de Investigación Clínica CIC · Oncomedica S.A. y 1 centro(s) más | 2017-09-11 – 2023-10-25 |
| [NCT04177108](https://clinicaltrials.gov/study/NCT04177108) | A Study of Ipatasertib in Combination With Atezolizumab and Paclitaxel as a Treatment for Participants With Locally Advanced or Metastatic Triple-Nega… | Phase 3 | Completed | 242 | Clinica del Country · Oncólogos de Occidente | 2019-11-25 – 2023-02-28 |
| [NCT04740918](https://clinicaltrials.gov/study/NCT04740918) | A Study of Trastuzumab Emtansine in Combination With Atezolizumab or Placebo as a Treatment for Participants With Human Epidermal Growth Factor 2 (HER… | Phase 3 | Terminated | 96 | Clinica Vida · Oncomedica S.A. | 2021-06-07 – 2024-06-19 |
| [NCT03498521](https://clinicaltrials.gov/study/NCT03498521) | A Phase II Randomized Study Comparing the Efficacy and Safety of Targeted Therapy or Cancer Immunotherapy Versus Platinum-Based Chemotherapy in Patien… | Phase 2 | Completed | 529 | Clinica del Country · Inst. Nacional de Cancerologia · Oncomedica S.A. | 2018-07-10 – 2024-11-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-atezolizumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20145962 | TECENTRIQ® | SOLUCION INYECTABLE | ATEZOLIZUMAB | Vigente |
| 20268975 | TECENTRIQ® SOLUCIÓN PARA INYECCIÓN 1875MG | SOLUCION INYECTABLE | ATEZOLIZUMAB | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Titular: F. Hoffmann-La Roche Ltd. Producto de un solo principio activo; el estado actual de cada registro figura en la tabla anterior.

<!-- review:begin co-lic-20261201s-atezolizumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Estado: vigente, producto de un solo principio activo." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-atezolizumab-1 -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia (anticuerpo anti-PD-L1) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-atezolizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Atezolizumab los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | F. HOFFMANN - LA ROCHE LTD. | 2 |
| Descripción ATC | ATEZOLIZUMAB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-atezolizumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 75 interacciones en la base consultada. Estas son algunas de las principales:
  - **Mayores**: adalimumab, baricitinib y vacuna BCG de cepa Tice con antígeno vivo.
  - **Moderadas**: corticosteroides (hidrocortisona, triamcinolona, betametasona, budesonida, dexametasona, prednisolona, prednisona, metilprednisolona y deflazacort), roflumilast, azatioprina, alefacept, alemtuzumab, anakinra, la vacuna antitetánica con toxoide inactivado y la vacuna contra el ántrax, entre otros.

Para advertencias y contraindicaciones, consultar el prospecto, ya que el texto del registro no estaba disponible para este análisis.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para el adenocarcinoma del ligamento uterino se basa únicamente en el modelo, sin ensayos clínicos ni publicaciones que estudien directamente esta enfermedad (nivel L5). Además, falta la información de seguridad del prospecto, por lo que no es posible avanzar en la evaluación de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda dirigida de literatura y ensayos sobre el adenocarcinoma del ligamento uterino y tumores ginecológicos afines.
- Evaluar la expresión de PD-L1 en este tipo tumoral.
- Considerar priorizar la indicación de carcinoma endocervical, que ya cuenta con ensayos clínicos directos, aunque pequeños y sin resultados disponibles.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | „Estado: vigente“ → estado en la tabla anterior | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

