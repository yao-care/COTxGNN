---
layout: default
title: Pembrolizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 505
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Pembrolizumab: nueva indicación predicha, Fibromatosis gingival (nivel de evidencia L5). Indicación original: No especificada en el registro"
monitor_inn: "PEMBROLIZUMAB"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Pembrolizumab: De Indicación No Especificada en el Registro a Fibromatosis Gingival
{: .text-alpha }

## Resumen en Una Frase

Pembrolizumab (KEYTRUDA® en los datos del INVIMA) es un anticuerpo monoclonal que bloquea el receptor PD-1. En el registro sanitario colombiano la indicación aparece solo como el nombre del propio fármaco, sin detalle. En el ámbito internacional se usa en cáncer, como melanoma, cáncer de pulmón y otros tumores sólidos.
El modelo TxGNN predice que podría ser efectivo para **fibromatosis gingival**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción: se trata de una predicción puramente computacional.

<!-- review:begin co-lic-20261201s-pembrolizumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Pembrolizumab (comercializado como KEYTRUDA®) es un anticuerpo monoclonal que bloquea el receptor PD-1." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-pembrolizumab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto del registro solo indica "PEMBROLIZUMAB") |
| Nueva Indicación Predicha | Fibromatosis gingival |
| Puntaje de Prediccion TxGNN | 0.9940 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decision Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción formal del mecanismo de acción. Según la información farmacológica disponible, pembrolizumab es un anticuerpo que se une a PD-1 (CD279, gen *PDCD1*). Al bloquear esta vía, restablece la actividad de los linfocitos T contra las células tumorales. Su eficacia está demostrada en múltiples cánceres, como melanoma, cáncer de pulmón de células no pequeñas, cáncer de cabeza y cuello, y tumores con inestabilidad de microsatélites.

La fibromatosis gingival es un sobrecrecimiento del tejido de las encías, de origen hereditario o inducido por fármacos. **No se ha establecido un vínculo mecanístico** con el bloqueo de PD-1, y no se conoce un papel de este bloqueo en esa enfermedad. El puntaje alto (0.9940) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni clínica.

Por lo tanto, esta predicción debe considerarse una hipótesis sin respaldo. Además, el bloqueo de PD-1 conlleva riesgo de eventos adversos inmunomediados, lo que haría difícil justificar su uso en una condición benigna.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para fibromatosis gingival.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para fibromatosis gingival.

---

<!-- review:begin co-lt-20261225-pembrolizumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Pembrolizumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03486873](https://clinicaltrials.gov/study/NCT03486873) | Long-term Safety and Efficacy Extension Study for Participants With Advanced Tumors Who Are Currently on Treatment or in Follow-up in a Pembrolizumab… | Phase 3 | Recruiting | 3500 | Promotora Médica Las Américas S.A. ( Site 2702) · Fundacion Colombiana de Cancerología Clinica Vida ( Site 2707) · Clinica de la Costa S.A.S. ( Site 2705) y 7 centro(s) más | 2018-08-21 – 2043-08-04 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Promotora Médica Las Américas S.A. ( Site 6302) · FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 6311) · Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia ( Site 6309) y 3 centro(s) más | 2025-06-30 – 2034-12-29 |
| [NCT05239728](https://clinicaltrials.gov/study/NCT05239728) | A Study of Belzutifan (MK-6482) Plus Pembrolizumab (MK-3475) Versus Placebo Plus Pembrolizumab in Participants With Clear Cell Renal Cell Carcinoma Po… | Phase 3 | Active Not Recruiting | 1841 | Clinica de la Costa S.A.S. ( Site 0506) · Administradora Country S.A. - Clinica del Country ( Site 0504) · Sociedad De Oncologia Y Hematologia Del Cesar-Oncology ( Site 0505) y 1 centro(s) más | 2022-03-15 – 2029-09-28 |
| [NCT04736706](https://clinicaltrials.gov/study/NCT04736706) | A Study of Pembrolizumab (MK-3475) in Combination With Belzutifan (MK-6482) and Lenvatinib (MK-7902), or Pembrolizumab/Quavonlimab (MK-1308A) in Combi… | Phase 3 | Active Not Recruiting | 1688 | Instituto de Cancerología S.A Clínica de las Americas (ICCLA) ( Site 0500) · Clinica de la Costa S.A.S. ( Site 0502) · Administradora Country SA - Clinica del Country ( Site 0504) y 4 centro(s) más | 2021-04-14 – 2027-04-22 |
| [NCT05665595](https://clinicaltrials.gov/study/NCT05665595) | A Study of Adjuvant Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab for Resected High-Risk Melanoma in Participants With High-Risk Stage II… | Phase 3 | Terminated | 1594 | Instituto de Cancerología ( Site 0356) · Fundación Colombiana de Cancerología Clínica Vida ( Site 0355) · Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia-Center Investigator ( Site 0358) y 2 centro(s) más | 2023-01-19 – 2025-09-24 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Instituto Nacional de Cancerologia E.S.E ( Site 0605) · Sociedad de Oncología Y Hematología del Cesar S.A.S. ( Site 0608) · Oncomedica S.A. ( Site 0606) y 1 centro(s) más | 2018-11-08 – 2025-03-03 |
| [NCT06393374](https://clinicaltrials.gov/study/NCT06393374) | Sacituzumab Tirumotecan (MK-2870) Plus Pembrolizumab Versus TPC in TNBC Who Did Not Achieve pCR (MK-2870-012) | Phase 3 | Recruiting | 1530 | Clinica Somer ( Site 3704) · FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 3700) · Instituto Nacional De Cancerologia ( Site 3701) y 1 centro(s) más | 2024-06-24 – 2037-12-14 |
| [NCT03711032](https://clinicaltrials.gov/study/NCT03711032) | Efficacy and Safety of Pembrolizumab (MK-3475) in Combination With Bacillus Calmette-Guerin (BCG) in High-Risk Non-Muscle Invasive Bladder Cancer (HR… | Phase 3 | Active Not Recruiting | 1397 | Instituto de Cancerología-Oncology ( Site 1609) · Fundación Hospital San Vicente de Paúl - Rionegro - Centros Especializados o de Centros Especializad ( Site 1606) · Administradora Country S.A. - Clinica del Country ( Site 1607) y 5 centro(s) más | 2018-12-24 – 2034-11-20 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Biomelab S A S ( Site 2900) · Instituto Nacional de Cancerologia E.S.E ( Site 2910) · Clinica Colsanitas S.A. Sede Clinica Universitaria Colombia ( Site 2912) y 4 centro(s) más | 2018-12-18 – 2026-06-16 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Fundacion Colombiana de Cancerología Clinica Vida ( Site 0506) · FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 0507) · Sociedad De Oncología y Hematología Del Cesar SAS-Oncology ( Site 0501) y 2 centro(s) más | 2024-04-14 – 2032-06-11 |
| [NCT04191096](https://clinicaltrials.gov/study/NCT04191096) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus Enzalutamide Plus ADT in… | Phase 3 | Terminated | 1251 | Clinica de la Costa S.A.S. ( Site 2504) · Administradora Country SA - Clinica del Country ( Site 2507) · Instituto Nacional de Cancerologia E.S.E ( Site 2506) y 2 centro(s) más | 2020-02-12 – 2026-04-08 |
| [NCT03834493](https://clinicaltrials.gov/study/NCT03834493) | Study of Pembrolizumab (MK-3475) Plus Enzalutamide Versus Placebo Plus Enzalutamide in Participants With Metastatic Castration-resistant Prostate Canc… | Phase 3 | Terminated | 1244 | Hospital Pablo Tobon Uribe ( Site 1066) · Biomelab S A S ( Site 1067) · Clinica de la Costa S.A.S. ( Site 1073) y 5 centro(s) más | 2019-07-28 – 2026-06-08 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 68 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-pembrolizumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20085509 | KEYTRUDA® 100 MG | SOLUCION INYECTABLE | PEMBROLIZUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia (anticuerpo monoclonal anti-PD-1); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; en la práctica clínica se vigilan función tiroidea, hepática, renal y suprarrenal, dados los eventos adversos inmunomediados |
| Protección en Manejo | Consultar el prospecto y las normas institucionales de manejo de medicamentos oncológicos |

---

<!-- review:begin co-lf-20261225-pembrolizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Pembrolizumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | MERCK SHARP & DOHME CORP. | 1 |
| Descripción ATC | PEMBROLIZUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-pembrolizumab-1 -->

## Consideraciones de Seguridad

**Interacciones farmacológicas** (13 registradas):

- **Mayores:** lenalidomida, pomalidomida y talidomida.
- **Moderadas:** corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona y deflazacort).
- **Farmacología:** el blanco molecular es PD-1 (CD279).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para fibromatosis gingival es solo computacional (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible con el bloqueo de PD-1.

<!-- review:begin co-lic-20261105-pembrolizumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para fibromatosis gingival es solo computacional (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible con el bloqueo de PD-1. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pembrolizumab-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una justificación biológica de por qué el bloqueo de PD-1 sería relevante en la fibromatosis gingival.
- Estudios preclínicos o de mecanismo que respalden la hipótesis.
- Obtener el prospecto y revisar advertencias y contraindicaciones.
- Evaluar el balance riesgo-beneficio frente a los eventos adversos inmunomediados en una enfermedad benigna.

**Nota sobre otras predicciones:** el modelo generó otras ocho predicciones con puntajes similares (0.9928–0.9937), todas con decisión Hold. La más cercana al uso establecido de pembrolizumab es el tumor del surco pulmonar, para el cual no hay evidencia. Para el tumor benigno de pulmón y el tumor de células germinales de pulmón, las evidencias recuperadas se refieren a cánceres de pulmón malignos o a tumores sólidos en general, y no se pueden trasladar directamente. Ninguna de estas predicciones alcanza una evidencia específica suficiente.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado como KEYTRUDA®“ → KEYTRUDA® en los datos del INVIMA | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

