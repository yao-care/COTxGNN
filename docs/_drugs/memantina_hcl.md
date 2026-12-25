---
layout: default
title: Memantina Hcl
parent: Solo Predicción del Modelo (L5)
nav_order: 546
evidence_level: L5
indication_count: 4
drugbank_id: DB01043
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Memantina Hcl: nueva indicación predicha, Hipertensión pulmonar (pulmonary hypertension) (nivel de evidencia L5). Indicación original: MEMANTINA"
---

# Memantina Hcl
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Memantina Hcl: Hipertensión pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumen en Una Frase

Memantina es un antagonista no competitivo del receptor NMDA, comercializado en Colombia en múltiples presentaciones.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar (pulmonary hypertension)**,
pero actualmente **no hay ensayos clínicos** y solo hay **2 publicaciones** recuperadas, ninguna de las cuales estudia directamente memantina en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MEMANTINA |
| Nueva Indicación Predicha | Hipertensión pulmonar (pulmonary hypertension) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Memantina Hcl (traducción no oficial): «Se ha planteado la hipótesis de que la activación persistente de los receptores de N-metil-D-aspartato (NMDA) del sistema nervioso central por el aminoácido excitador glutamato contribuye a la sintomatología de la enfermedad de Alzheimer. Se postula que la memantina ejerce su efecto terapéutico mediante su acción como antagonista no competitivo (de canal abierto) de los receptores NMDA, de afinidad baja a moderada, que se une preferentemente a los canales catiónicos operados por receptores NMDA.» Texto original en inglés: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), versión del 2026-11-20; consultado el 2026-12-21). Según la información conocida, memantina actúa como antagonista no competitivo del receptor NMDA, y se ha discutido que la señalización de este receptor participa en la biología vascular pulmonar.

Las dos publicaciones recuperadas no respaldan directamente la predicción. Una describe la activación del receptor NMDA en relación con la sensibilidad a la insulina y el metabolismo lipídico (un vínculo indirecto, de tipo metabólico, que solo menciona de pasada la hipertensión arterial pulmonar). La otra es un estudio de fase 1 de farmacocinética y seguridad en voluntarios sanos chinos de MN-08, un derivado nitrato de memantina en desarrollo para hipertensión arterial pulmonar; se trata de un compuesto distinto, por lo que no constituye evidencia sobre memantina.

En consecuencia, el vínculo con la hipertensión pulmonar es, por ahora, únicamente una predicción del modelo, sin soporte clínico ni mecanístico directo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | Preclínico/Mecanístico | Theranostics | La activación del receptor NMDA regula la sensibilidad a la insulina y el metabolismo lipídico; la hipertensión pulmonar se menciona solo como contexto. |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | Fase 1 (farmacocinética/seguridad) | Clinical Drug Investigation | Seguridad, tolerabilidad y farmacocinética de MN-08 (derivado nitrato de memantina, compuesto distinto) en voluntarios sanos chinos. |

<!-- review:begin co-lt-20261225-memantina_hcl-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Memantina Hcl como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01592786](https://clinicaltrials.gov/study/NCT01592786) | An Open-Label Safety Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder, or Pervasive Developmental Disorder Not Otherwise Spec… | Phase 2 | Completed | 906 | Forest Investigative Site 227 · Forest Investigative Site 228 · Forest Investigative Site 226 | 2012-06 – 2013-08 |
| [NCT01592773](https://clinicaltrials.gov/study/NCT01592773) | Safety Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder or Pervasive Developmental Disorder Not Otherwise Specified (PDD-NOS) | Phase 2 | Terminated | 747 | Forest Investigative Site 228 · Forest Investigative Site 227 · Forest Investigative Site 226 | 2012-10 – 2014-03 |
| [NCT01592747](https://clinicaltrials.gov/study/NCT01592747) | Withdrawal Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder, or Pervasive Developmental Disorder Not Otherwise Specified Prev… | Phase 2 | Completed | 479 | Forest Investigative Site 228 · Forest Investigative Site 226 | 2012-09 – 2013-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-memantina_hcl-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19972340 | CORDURE ® 10 MG TABLETAS. | TABLETA RECUBIERTA | MEMANTINA | Vigente |
| 19988137 | MODUALZ® 10 MG | TABLETA RECUBIERTA | MEMANTINA | Vigente |
| 19991043 | MEMANTINA CLORHIDRATO 10 MG | TABLETA RECUBIERTA | MEMANTINA | Vigente |
| 20008985 | EBIXA® 20 MG | TABLETA CUBIERTA CON PELICULA | MEMANTINA | Vigente |
| 20008987 | EBIXA® 10 MG | TABLETA CUBIERTA CON PELICULA | MEMANTINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

Se muestran los 5 primeros registros de la lista; el texto de indicación en los registros locales solo contiene el nombre del principio activo.

<!-- review:begin co-lf-20261225-memantina_hcl-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Memantina Hcl los datos contienen 20 registro(s): 15 vigente(s) y 2 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 13 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Titular del registro | ALTADIS FARMACEUTICA S.A.S. | 3 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | LABORATORIOS MK S.A.S. | 2 |
| Titular del registro | LUNDBECK COLOMBIA S.A.S. | 2 |
| Titular del registro | SALUS PHARMA LABS S.A.S. | 2 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | MEMANTINA | 15 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-memantina_hcl-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN muy alto, pero no existen ensayos clínicos ni estudios que evalúen memantina en hipertensión pulmonar. El nivel de evidencia es L5 y la única señal relacionada corresponde a un compuesto distinto (MN-08).

**Para avanzar se necesita:**
- Estudios preclínicos que evalúen memantina en modelos de hipertensión pulmonar
- Datos detallados del mecanismo de acción y su relación con la vasculatura pulmonar
- Información de seguridad del prospecto (advertencias y contraindicaciones), en especial en pacientes con enfermedad cardiopulmonar
- Aclarar si los hallazgos de MN-08 son extrapolables a memantina

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

