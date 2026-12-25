---
layout: default
title: Sirolimus
parent: Solo Predicción del Modelo (L5)
nav_order: 588
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "sirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus: nueva indicación predicha, Liposarcoma (nivel de evidencia L5). Indicación original: SIROLIMUS"
---

# Sirolimus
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

## Sirolimus: Liposarcoma
{: .text-alpha }

## Resumen en Una Frase

Sirolimus es un inhibidor de la vía mTOR (mTORC1), utilizado como inmunosupresor.
El modelo TxGNN predice que podría ser efectivo para **liposarcoma (liposarcoma)**, pero por ahora solo hay **1 ensayo clínico** de Fase 2 sin resultados publicados y ninguna publicación que estudie directamente sirolimus en esta enfermedad, por lo que la evidencia es de nivel **L5**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SIROLIMUS |
| Nueva Indicación Predicha | Liposarcoma |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Sirolimus inhibe mTORC1, una vía que con frecuencia está activada en los sarcomas de tejidos blandos, incluido el liposarcoma (señalización PI3K/AKT/mTOR, con coamplificación de CDK4/MDM2 en los subtipos bien diferenciado y desdiferenciado). Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción del fármaco, por lo que este razonamiento se basa en el conocimiento general de la farmacología de sirolimus.

La lógica es que, si la vía mTOR impulsa el crecimiento del tumor, bloquearla podría frenarlo. Modelos en ratón han mostrado que la inhibición de mTOR puede prevenir el crecimiento tumoral en sarcomas. Sin embargo, esto es una hipótesis mecanística: no hay evidencia aleatorizada ni resultados publicados que confirmen eficacia en liposarcoma.

Además, la literatura disponible son sobre todo revisiones generales de sarcomas y datos indirectos de pacientes trasplantados, donde sirolimus se asocia con menor riesgo de cáncer. Esto no equivale a demostrar un efecto terapéutico en liposarcoma.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Fase 2 | Completado | 70 | Ensayo de un solo brazo, multicéntrico, de sirolimus más ciclofosfamida en liposarcoma mixoide y condrosarcoma metastásico o irresecable. No se dispone de resultados publicados ni registrados. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Revisión | Cancers | Panorama de nuevas terapias en sarcomas de tejidos blandos; no estudia directamente sirolimus en liposarcoma |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Revisión | Current Opinion in Oncology | Fundamento y resultados de ensayos con agentes dirigidos en sarcomas avanzados |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Revisión | Bulletin du Cancer | Tratamientos dirigidos en tumores raros del tejido conectivo y sarcomas |
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | ECA | J Am Soc Nephrol | En trasplante renal, sirolimus tras retirada temprana de ciclosporina redujo el riesgo de cáncer; no es un estudio en liposarcoma |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Revisión | Transplantation Proceedings | Tamizaje de cáncer en receptores de trasplante renal con inmunosupresión prolongada |

<!-- review:begin co-lt-20261225-sirolimus-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Sirolimus como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Oncologos del Occidente S.A | 2008-04 – 2015-04 |
| [NCT01646021](https://clinicaltrials.gov/study/NCT01646021) | Study of Ibrutinib (a Bruton's Tyrosine Kinase Inhibitor), Versus Temsirolimus in Patients With Relapsed or Refractory Mantle Cell Lymphoma Who Have R… | Phase 3 | Completed | 280 | Bogotá · Medellín | 2012-12-10 – 2016-12-15 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-sirolimus-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19914809 | RAPAMUNE 1.0 MG GRAGEAS | TABLETA CUBIERTA (GRAGEA) | SIROLIMUS | Vigente |
| 20264917 | GRAFTOMUS® 1 MG TABLETAS CUBIERTAS | TABLETA RECUBIERTA | SIROLIMUS | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-sirolimus-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-sirolimus-1 -->

<!-- review:begin co-lf-20261225-sirolimus-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sirolimus los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA CUBIERTA (GRAGEA) | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | PFIZER S.A.S. | 1 |
| Titular del registro | DR. REDDY´S LABORATORIES LIMITED | 1 |
| Descripción ATC | SIROLIMUS | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sirolimus-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 645 interacciones. Entre las de nivel mayor figuran anfotericina B (y su complejo lipídico), mesalazina, balsalazida y claritromicina. Entre las de nivel moderado figuran antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, canagliflozina, dapagliflozina, clorpropamida, albiglutida), corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), aprepitant y cimetidina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Solo existe un ensayo de Fase 2 de un solo brazo sin resultados publicados, y ningún estudio publicado evalúa sirolimus en liposarcoma; por ello la evidencia es de nivel L5 y se basa principalmente en la predicción del modelo y en la plausibilidad mecanística.

**Para avanzar se necesita:**
- Obtener los resultados del ensayo NCT02821507 (eficacia y seguridad por subtipo de liposarcoma)
- Datos detallados del mecanismo de acción y de la actividad de la vía mTOR en liposarcoma
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evidencia aleatorizada o prospectiva específica en liposarcoma antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

