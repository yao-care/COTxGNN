---
layout: default
title: Ranibizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 548
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
monitor_inn: "RANIBIZUMAB"
predicted_indications: ["tetanic cataract", "immature cataract", "mature cataract", "craniostenosis cataract", "diabetes mellitus type 2 associated cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "hemorrhagic disease of newborn"]
description: "Ranibizumab: nueva indicación predicha, Tetanic cataract (nivel de evidencia L5). Indicación original: RANIBIZUMAB"
---

# Ranibizumab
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

## Ranibizumab: Tetanic cataract
{: .text-alpha }

## Resumen en Una Frase

Ranibizumab es un fragmento de anticuerpo anti-VEGF, registrado en Colombia como Lucentis® (solución inyectable); el texto de indicación del registro sanitario solo consigna el nombre del fármaco.
El modelo TxGNN predice que podría ser efectivo para **catarata tetánica**,
con **20 publicaciones** identificadas (incluidos ensayos aleatorizados y análisis post hoc de estudios de Fase 3 como RIDE/RISE) y **ningún ensayo clínico registrado** en los datos compilados para este informe.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RANIBIZUMAB |
| Nueva Indicación Predicha | Tetanic cataract |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 (provisional: se basa en los títulos de la literatura, sin ensayos registrados; debe verificarse) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ranibizumab (traducción no oficial): «Los productos de ranibizumab se unen al sitio de unión al receptor de las formas activas del VEGF-A, incluida la forma escindida biológicamente activa de esta molécula, el VEGF110. Se ha demostrado que el VEGF-A provoca neovascularización y extravasación en modelos de angiogénesis ocular y de oclusión vascular, y se cree que contribuye a la fisiopatología de la DMAE neovascular, la NVC miópica, la RD, el EMD y el edema macular tras una OVR.» Texto original en inglés: "Ranibizumab products bind to the receptor binding site of active forms of VEGF-A, including the biologically active, cleaved form of this molecule, VEGF110. VEGF-A has been shown to cause neovascularization and leakage in models of ocular angiogenesis and vascular occlusion and is thought to contribute to pathophysiology of neovascular AMD, mCNV, DR, DME and macular edema following RVO." ([DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a), versión del 2026-11-05; consultado el 2026-11-19). Según la información conocida, ranibizumab es un fragmento de anticuerpo que inhibe el factor de crecimiento endotelial vascular A (VEGF-A). Su uso está bien establecido en enfermedades oculares con componente vascular y de permeabilidad.

En la retinopatía diabética, el VEGF impulsa la fuga vascular y la neovascularización de la retina, y los niveles de VEGF en suero y vítreo están elevados en los ojos afectados. Por ello, bloquear esta vía tiene una base mecanística directa. La indicación original no está detallada en el registro colombiano, pero ranibizumab es un fármaco oftalmológico y la nueva indicación pertenece al mismo ámbito de enfermedad retiniana.

El respaldo proviene de análisis post hoc de los ensayos de Fase 3 RIDE/RISE, que mostraron regresión de la gravedad de la retinopatía con ranibizumab, y de un ensayo aleatorizado reciente (Pavilion) con el sistema de liberación por puerto con ranibizumab en retinopatía diabética no proliferativa. Dado que no se aportaron registros de ensayos, el nivel L1 debe confirmarse con los textos completos y los registros originales.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación en los datos compilados. Los estudios RIDE/RISE (NCT00473382 / NCT00473330) se mencionan en la literatura, pero no figuran como registros en los datos.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40048178](https://pubmed.ncbi.nlm.nih.gov/40048178/) | 2025 | ECA | JAMA Ophthalmology | Ensayo Pavilion: sistema de liberación por puerto con ranibizumab frente a observación en retinopatía diabética no proliferativa sin edema macular |
| [42219053](https://pubmed.ncbi.nlm.nih.gov/42219053/) | 2026 | Revisión sistemática/metaanálisis | Eur J Pharmacol | Liberación sostenida de ranibizumab por puerto en retinopatía diabética y edema macular diabético |
| [36774994](https://pubmed.ncbi.nlm.nih.gov/36774994/) | 2023 | Metaanálisis (análisis post hoc de ECA) | Ophthalmology Retina | Relación entre la gravedad basal de la retinopatía y el tiempo hasta la resolución del edema macular con ranibizumab |
| [32606578](https://pubmed.ncbi.nlm.nih.gov/32606578/) | 2020 | Análisis post hoc de ECA | Clin Ophthalmol | Predictores de regresión temprana de la retinopatía diabética con ranibizumab en RIDE/RISE |
| [33966556](https://pubmed.ncbi.nlm.nih.gov/33966556/) | 2021 | Revisión | Expert Opin Biol Ther | Ranibizumab ha demostrado eficacia en retinopatía diabética y edema macular diabético |
| [40347224](https://pubmed.ncbi.nlm.nih.gov/40347224/) | 2025 | Revisión sistemática y análisis económico | Health Technol Assess | Fármacos anti-VEGF frente a fotocoagulación láser en retinopatía diabética |
| [39673354](https://pubmed.ncbi.nlm.nih.gov/39673354/) | 2025 | Revisión sistemática/metaanálisis | Health Technol Assess | Comparación de anti-VEGF y láser en retinopatía diabética |
| [36161830](https://pubmed.ncbi.nlm.nih.gov/36161830/) | 2022 | Análisis de extensión abierta | BMJ Open Ophthalmol | Cambios en la escala de gravedad de la retinopatía con tratamiento menos frecuente (RIDE/RISE) |
| [30234859](https://pubmed.ncbi.nlm.nih.gov/30234859/) | 2018 | Análisis secundario de ECA | Retina | Cambios en la gravedad de la retinopatía a 5 años con ranibizumab (DRCR.net Protocolo I) |
| [40969370](https://pubmed.ncbi.nlm.nih.gov/40969370/) | 2025 | Cohorte retrospectiva | Front Endocrinol | Nomograma para predecir la respuesta a anti-VEGF más láser en retinopatía no proliferativa grave |

---

<!-- review:begin co-lt-20261225-ranibizumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ranibizumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00637377](https://clinicaltrials.gov/study/NCT00637377) | Vascular Endothelial Growth Factor (VEGF) Trap-Eye: Investigation of Efficacy and Safety in Wet Age-Related Macular Degeneration (AMD) | Phase 3 | Completed | 1240 | Medellín · Bogotá · Cali | 2008-04 – 2011-08 |
| [NCT06957080](https://clinicaltrials.gov/study/NCT06957080) | A Study of 2 Doses of Remigromig (EYE103) Compared With Ranibizumab (0.5 mg) in Participants With DME | Phase 2/3 | Active Not Recruiting | 1054 | Barranquilla, Colombia · Bogata, Colombia · Cali, Colombia y 2 centro(s) más | 2025-04-16 – 2028-01-11 |
| [NCT04757610](https://clinicaltrials.gov/study/NCT04757610) | OPT-302 With Ranibizumab in Neovascular Age-related Macular Degeneration (nAMD) | Phase 3 | Terminated | 986 | ShORe Investigational Site | 2021-03-12 – 2025-03-31 |
| [NCT06571045](https://clinicaltrials.gov/study/NCT06571045) | A Study to Evaluate the Efficacy and Safety of 2 Doses of Remigromig (EYE103) Compared With Ranibizumab (0.5 mg) in Participants With DME | Phase 2/3 | Active Not Recruiting | 984 | Medellin, Colombia · Barranquilla, Colombia · Bogota, Columbia y 1 centro(s) más | 2024-08-07 – 2027-08-14 |
| [NCT02462928](https://clinicaltrials.gov/study/NCT02462928) | A Safety and Efficacy Study of Abicipar Pegol in Participants With Neovascular Age-related Macular Degeneration | Phase 3 | Completed | 939 | Centro Medico Imbanaco · Fundacion Oftalmologica Nacional - FUNDONAL | 2015-06-25 – 2019-06-19 |
| [NCT01780935](https://clinicaltrials.gov/study/NCT01780935) | Efficacy and Safety of Two Treatment Regimens of 0.5 mg Ranibizumab Intravitreal Injections Guided by Functional and/or Anatomical Criteria, in Patien… | Phase 3 | Completed | 671 | Novartis Investigative Site | 2013-06-03 – 2015-07-09 |
| [NCT01940900](https://clinicaltrials.gov/study/NCT01940900) | A Phase 3 Safety and Efficacy Study of Fovista® (E10030) Intravitreous Administration in Combination With Lucentis® Compared to Lucentis® Monotherapy | Phase 3 | Terminated | 627 | Bogotá · Cali · Medellín | 2013-08 – 2016-12 |
| [NCT02222207](https://clinicaltrials.gov/study/NCT02222207) | Regorafenib Eye Drops: Investigation of Efficacy and Safety in Neovascular Age Related Macular Degeneration | Phase 2 | Terminated | 52 | Bogotá | 2014-10 – 2015-06 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 8 registros; la tabla muestra 8, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ranibizumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19977793 | LUCENTIS® 10 MG /ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | RANIBIZUMAB | Vigente |
| 20275238 | RANIVISIO® | SOLUCION INYECTABLE | RANIBIZUMAB | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ranibizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ranibizumab los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | NOVARTIS PHARMA AG | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Descripción ATC | RANIBIZUMAB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ranibizumab-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: enfermedad infecciosa ocular y conjuntivitis.
- **Interacciones farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.
- Reporte de caso relevante: síndrome de bloqueo capsular tras una inyección intravítrea de ranibizumab (PMID 38476863).

Consultar el prospecto para el resto de la información de seguridad (advertencias y contraindicaciones formales).

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
El vínculo mecanístico (inhibición de VEGF) es directo y la literatura incluye ensayos aleatorizados y análisis de estudios de Fase 3 en retinopatía diabética. Sin embargo, no hay ensayos registrados en los datos y faltan los datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-ranibizumab-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Sin embargo, no hay ensayos registrados en los datos, el único registro sanitario colombiano está cancelado y faltan los datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ranibizumab-2 -->

**Para avanzar se necesita:**
- Verificar los textos completos y los registros de ensayos (RIDE/RISE, Pavilion) para confirmar el nivel L1.
- Obtener del sitio de INVIMA el prospecto con advertencias y contraindicaciones.
- Confirmar el mecanismo de acción en DrugBank.
- Definir un plan de monitoreo de seguridad ocular (infecciones, inflamación, presión intraocular) para la vía intravítrea.

<!-- review:begin co-lic-20261031-ranibizumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria en Colombia (registro cancelado) y la disponibilidad de otros productos con ranibizumab. / Definir un plan de monitoreo de seguridad ocular (infecciones, inflamación, presión intraocular) para la vía intravítrea." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-ranibizumab-1 -->

**Otras predicciones del modelo (todas con decisión Hold):** las predicciones relativas a distintos tipos de catarata y a la enfermedad hemorrágica del recién nacido carecen de respaldo mecanístico o clínico y probablemente son artefactos del modelo TxGNN (aprendizaje profundo); no se recomienda avanzar con ellas.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registro cancelado) y la disponibilidad de otros productos con ranibizumab" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Sin embargo, no hay ensayos registrados en los datos, el úni…» → «Sin embargo, no hay ensayos registrados en los datos y falta…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 8 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

