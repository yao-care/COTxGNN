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

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

