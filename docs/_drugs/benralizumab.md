---
layout: default
title: Benralizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 99
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Benralizumab: nueva indicación predicha, Trombocitopenia por destrucción inmune (nivel de evidencia L5). Indicación original: Benralizumab"
monitor_inn: "BENRALIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "dermatitis", "acne keloid", "neonatal dermatomyositis", "amyopathic dermatomyositis"]
---

# Benralizumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Benralizumab: De Benralizumab (indicación no detallada en el registro) a Trombocitopenia por Destrucción Inmune
{: .text-alpha }

## Resumen en Una Frase

Benralizumab es un anticuerpo monoclonal dirigido contra el receptor alfa de la interleucina 5 (IL-5Rα) que figura en los datos del INVIMA como FASENRA®. Según la información de otras fuentes, se usa como tratamiento de mantenimiento adicional en asma eosinofílica grave.
El modelo TxGNN predice que podría ser efectivo para **trombocitopenia por destrucción inmune**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

<!-- review:begin co-lic-20261201s-benralizumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Benralizumab es un anticuerpo monoclonal dirigido contra el receptor alfa de la interleucina 5 (IL-5Rα), comercializado en Colombia como FASENRA®." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-benralizumab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Benralizumab (el registro sanitario no detalla la indicación; según otras fuentes: asma eosinofílica grave) |
| Nueva Indicación Predicha | Trombocitopenia por destrucción inmune |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Benralizumab es un anticuerpo anti-IL-5Rα que depleta eosinófilos y basófilos mediante citotoxicidad celular dependiente de anticuerpos (ADCC). Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Benralizumab (traducción no oficial): «El benralizumab es un anticuerpo monoclonal (IgG1, kappa) humanizado y afucosilado que se une directamente a la subunidad alfa del receptor de la interleucina-5 humana (IL-5Rα) con una constante de disociación de 11 pM. El receptor de la IL-5 se expresa en la superficie de los eosinófilos y los basófilos.» Texto original en inglés: "Benralizumab is a humanized afucosylated, monoclonal antibody (IgG1, kappa) that directly binds to the alpha subunit of the human interleukin-5 receptor (IL-5Rα) with a dissociation constant of 11 pM. The IL-5 receptor is expressed on the surface of eosinophils and basophils." ([DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784), versión del 2026-05-13; consultado el 2026-11-19).

Los datos compilados no respaldan una ruta mecanística clara entre la depleción de eosinófilos y la trombocitopenia inmune. Solo en casos raros de citopenias autoinmunes asociadas a eosinófilos podría existir alguna relevancia, y esto es especulativo.

El puntaje alto (0.9934) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Sin estudios reales, esta predicción debe considerarse una hipótesis sin validar.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

---

<!-- review:begin co-lt-20261225-benralizumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Benralizumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02155660](https://clinicaltrials.gov/study/NCT02155660) | Efficacy and Safety of Benralizumab in Moderate to Very Severe Chronic Obstructive Pulmonary Disease (COPD) With Exacerbation History | Phase 3 | Completed | 2255 | Research Site | 2014-06-25 – 2018-04-09 |
| [NCT04053634](https://clinicaltrials.gov/study/NCT04053634) | Efficacy and Safety of Benralizumab in Moderate to Very Severe Chronic Obstructive Pulmonary Disease (COPD) With a History of Frequent Exacerbations | Phase 3 | Completed | 689 | Research Site | 2019-08-26 – 2025-07-28 |
| [NCT03557307](https://clinicaltrials.gov/study/NCT03557307) | Study to Evaluate Efficacy and Safety of Benralizumab in Reducing Oral Corticosteroid Use in Adult Patients With Severe Asthma | Phase 3 | Completed | 598 | Research Site | 2018-08-01 – 2022-03-24 |
| [NCT01238861](https://clinicaltrials.gov/study/NCT01238861) | Study to Evaluate the Efficacy and Safety of MEDI-563 in Adults With Uncontrolled Asthma | Phase 2 | Completed | 964 | Research Site | 2010-12 – 2013-08 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-benralizumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20145261 | FASENRA® | SOLUCION INYECTABLE | BENRALIZUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-benralizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Benralizumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 1 |
| Descripción ATC | BENRALIZUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-benralizumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** La consulta se completó y solo identificó la interacción farmacológica con su diana, el receptor alfa de la interleucina 5 (IL5RA), sin nivel de gravedad clínica asignado.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe una vía mecanística plausible entre la depleción de eosinófilos y la trombocitopenia inmune.

<!-- review:begin co-lic-20261105-benralizumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe una vía mecanística plausible entre la depleción de eosinófilos y la trombocitopenia inmune. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-benralizumab-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank
- Prospecto de INVIMA con advertencias y contraindicaciones, necesario para el tamizaje de seguridad
- Revisión mecanística y de literatura que justifique un vínculo con la trombocitopenia inmune

<!-- review:begin co-lic-20261031-benralizumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Revisión mecanística y de literatura que justifique un vínculo con la trombocitopenia inmune / Aclarar la situación regulatoria (registro cancelado) y la disponibilidad del producto en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-benralizumab-1 -->

---

**Nota sobre otras predicciones:** Entre las otras indicaciones predichas, la **dermatitis** (TxGNN 0.9916) es la que tiene más respaldo, con nivel L2 y recomendación de "pregunta de investigación". Incluye 3 ensayos de Fase 2: NCT03563066 (completado, n=20, estudio mecanístico en dermatitis atópica), NCT04605094 (terminado, n=194, controlado con placebo; debe verificarse el motivo de terminación) y NCT06734884 (aún no reclutando, n=96, DRESS). La literatura asociada consiste mayormente en revisiones y no en datos directos de eficacia. Las predicciones de acné queloide y dermatomiositis (neonatal y amiopática) carecen de evidencia (L5, Hold).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registro cancelado) y la disponibilidad del producto en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784) |
| 2026-12-01 | „comercializado en Colombia como FASENRA®“ → figura en los datos del INVIMA como FASENRA® | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

