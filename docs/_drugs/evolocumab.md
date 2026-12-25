---
layout: default
title: Evolocumab
parent: Solo Predicción del Modelo (L5)
nav_order: 275
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Evolocumab: nueva indicación predicha, Forma sintomática de hemofilia en mujeres portadoras (nivel de evidencia L5). Indicación original: Evolocumab"
monitor_inn: "EVOLOCUMAB"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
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

## Evolocumab: De Hipercolesterolemia (LDL-C elevado) a Forma sintomática de hemofilia en mujeres portadoras
{: .text-alpha }

## Resumen en Una Frase

Evolocumab es un anticuerpo monoclonal que inhibe PCSK9 y se utiliza para reducir el colesterol LDL en pacientes con hipercolesterolemia que no logran controlarlo con los tratamientos disponibles.
El modelo TxGNN predice que podría ser efectivo para la **forma sintomática de hemofilia en mujeres portadoras**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Evolocumab (el registro sanitario solo indica el nombre del principio activo; según la información farmacológica disponible, se usa en hipercolesterolemia) |
| Nueva Indicación Predicha | Forma sintomática de hemofilia en mujeres portadoras |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Evolocumab (traducción no oficial): «El evolocumab es una IgG2 monoclonal humana dirigida contra la proproteína convertasa subtilisina/kexina tipo 9 (PCSK9) humana. La PCSK9 se une al receptor de lipoproteínas de baja densidad (LDLR) en la superficie de los hepatocitos para promover la degradación del LDLR en el hígado.» Texto original en inglés: "Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e), versión del 2026-10-12; consultado el 2026-11-19). Según la información farmacológica conocida, evolocumab es un anticuerpo monoclonal dirigido contra la proproteína convertasa subtilisina/kexina tipo 9 (PCSK9). Al bloquearla, preserva los receptores hepáticos de LDL y reduce el colesterol LDL.

La relación con la nueva indicación es débil. La hemofilia en mujeres portadoras es un trastorno ligado al cromosoma X causado por deficiencia de factor VIII o IX, y no tiene un vínculo mecanístico plausible con la inhibición de PCSK9. El alto puntaje de TxGNN (0.9982) parece ser un artefacto del modelo TxGNN (aprendizaje profundo), sin sustento biológico.

Por lo tanto, esta predicción no debe interpretarse como una hipótesis terapéutica creíble sin evidencia adicional.

Otras indicaciones predichas, todas con evidencia L5 y recomendación Hold:

| Indicación Predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Deficiencia familiar de apolipoproteína C-II | 0.9950 | Conexión tenue con el metabolismo lipídico; la inhibición de PCSK9 no corrige el defecto de activación de la lipoproteína lipasa |
| Púrpura trombocitopénica | 0.9942 | Sin conexión mecanística conocida |
| Deficiencia de factor XI | 0.9929 | Sin acción conocida sobre la cascada de coagulación |
| Hemofilia A con anomalía vascular | 0.9922 | Vía no relacionada con PCSK9 |
| Enfermedad de actividad catalítica | 0.9908 | Término inespecífico de ontología; no evaluable como indicación clínica |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-evolocumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario (fabricante: Amgen Manufacturing Limited LLC) está cancelado, por lo que actualmente no hay producto vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-evolocumab-2 -->

---

<!-- review:begin co-lt-20261225-evolocumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Evolocumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01764633](https://clinicaltrials.gov/study/NCT01764633) | Further Cardiovascular Outcomes Research With PCSK9 Inhibition in Subjects With Elevated Risk | Phase 3 | Completed | 27564 | Research Site | 2013-02-08 – 2016-11-11 |
| [NCT02662569](https://clinicaltrials.gov/study/NCT02662569) | Safety and Efficacy of Evolocumab in Combination With Statin Therapy in Adults With Diabetes and Hyperlipidemia or Mixed Dyslipidemia | Phase 3 | Completed | 986 | Research Site | 2016-04-14 – 2017-12-06 |
| [NCT02624869](https://clinicaltrials.gov/study/NCT02624869) | Safety, Tolerability and Efficacy of Evolocumab (AMG 145) in Children With Inherited Elevated Low-density Lipoprotein Cholesterol (Familial Hyperchole… | Phase 3 | Completed | 163 | Research Site | 2016-09-10 – 2021-06-01 |
| [NCT02392559](https://clinicaltrials.gov/study/NCT02392559) | Trial Assessing Efficacy, Safety and Tolerability of Proprotein Convertase Subtilisin/Kexin Type 9 (PCSK9) Inhibition in Paediatric Subjects With Gene… | Phase 3 | Completed | 158 | Research Site | 2016-03-24 – 2019-11-25 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-evolocumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20087350 | REPATHA® 140 MG/ML | SOLUCION INYECTABLE | EVOLOCUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-evolocumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Evolocumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | AMGEN MANUFACTURING LIMITED LLC | 1 |
| Descripción ATC | EVOLOCUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-evolocumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: La consulta se completó con 1 registro, que corresponde a la interacción farmacológica con su diana, PCSK9 (proproteína convertasa subtilisina/kexina tipo 9). Es una relación de farmacología (unión del anticuerpo a su diana) y no una interacción medicamentosa clínica con nivel de gravedad asignado.

Para advertencias y contraindicaciones, consultar el prospecto, ya que no se dispone de esa información en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Las seis indicaciones predichas carecen de ensayos clínicos y de literatura (nivel L5), y no existe un vínculo mecanístico plausible entre la inhibición de PCSK9 y la hemofilia en portadoras.

<!-- review:begin co-lic-20261105-evolocumab-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Las seis indicaciones predichas carecen de ensayos clínicos y de literatura (nivel L5), y no existe un vínculo mecanístico plausible entre la inhibición de PCSK9 y la hemofilia en portadoras. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-evolocumab-3 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), que es un vacío de información bloqueante para el tamizaje de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Aclarar la indicación original aprobada, ya que el registro solo menciona el nombre del principio activo
- Reevaluar la utilidad de las predicciones; solo la deficiencia de apolipoproteína C-II tiene una conexión biológica tenue y podría justificar una revisión de literatura preliminar

<!-- review:begin co-lic-20261031-evolocumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Reevaluar la utilidad de las predicciones; solo la deficiencia de apolipoproteína C-II tiene una conexión biológica tenue y podría justificar una revisión de literatura preliminar / Confirmar la situación de comercialización en Colombia (registro cancelado)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-evolocumab-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Confirmar la situación de comercialización en Colombia (registro cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El único registro sanitario (fabricante: Amgen Manufacturing Limited LLC) está cancelado, por lo que actualmente no hay producto vigente en " | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

