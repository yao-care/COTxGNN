---
layout: default
title: Adenosina
parent: Solo Predicción del Modelo (L5)
nav_order: 33
evidence_level: L5
indication_count: 1
drugbank_id: DB00640
monitor_inn: "Adenosine"
predicted_indications: ["obsolete bundle branch block"]
last_modified_at: 2026-12-22
description: "Adenosina: nueva indicación predicha, Bloqueo de rama obsoleto (obsolete bundle branch block) (nivel de evidencia L5). Indicación original: ADENOSINA"
---

# Adenosina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Adenosina: Bloqueo de rama obsoleto (obsolete bundle branch block)
{: .text-alpha }

## Resumen en Una Frase

Adenosina es un nucleósido de purina endógeno que se comercializa en Colombia como solución inyectable. El modelo TxGNN predice que podría ser efectiva para **bloqueo de rama obsoleto (obsolete bundle branch block)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ADENOSINA |
| Nueva Indicación Predicha | Bloqueo de rama obsoleto (obsolete bundle branch block) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Adenosina (traducción no oficial): «Adenosina Inyectable enlentece el tiempo de conducción a través del nódulo A-V, puede interrumpir las vías de reentrada a través del nódulo A-V y puede restablecer el ritmo sinusal normal en pacientes con taquicardia supraventricular paroxística (TSVP), incluida la TSVP asociada al síndrome de Wolff-Parkinson-White. Adenosina Inyectable es antagonizada de forma competitiva por las metilxantinas, como la cafeína y la teofilina, y potenciada por los bloqueantes del transporte de nucleósidos, como el dipiridamol.» Texto original en inglés: "Adenosine Injection slows conduction time through the A-V node, can interrupt the reentry pathways through the A-V node, and can restore normal sinus rhythm in patients with paroxysmal supraventricular tachycardia (PSVT), including PSVT associated with Wolff-Parkinson-White Syndrome. Adenosine Injection is antagonized competitively by methylxanthines such as caffeine and theophylline, and potentiated by blockers of nucleoside transport such as dipyridamole." ([DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30), versión del 2026-08-31; consultado el 2026-12-21). Según el conocimiento farmacológico general, la adenosina actúa sobre los receptores A1 del nodo auriculoventricular (AV) y del tejido auricular. Activa canales de potasio tipo GIRK (similares a IKACh) y suprime la conducción dependiente de calcio, lo que enlentece o bloquea de forma transitoria la conducción por el nodo AV. Esta es la base de su uso en la terminación de taquicardias supraventriculares.

La relación con el bloqueo de rama solo es plausible de manera indirecta, por ejemplo como sonda farmacológica diagnóstica de la integridad del sistema de conducción. Como la adenosina actúa sobre todo en el nodo AV y no en el sistema His-Purkinje, no hay respaldo mecanístico para un beneficio terapéutico en el bloqueo de rama. Incluso podría empeorar los trastornos de conducción.

El puntaje alto (0,9994) proviene únicamente de la predicción del modelo y no tiene respaldo clínico ni bibliográfico. Además, el término de la enfermedad está marcado como "obsoleto", lo que sugiere una entrada desactualizada de la ontología, que podría haberse fusionado con un concepto actual de trastorno de conducción. Por ello, el puntaje podría reflejar un artefacto taxonómico y no una señal terapéutica real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20058380 | ADENOSINA 6MG / 2 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20139028 | ADENOSINA SOLUCION INYECTABLE 6MG/2ML | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20148959 | ADENOTROY | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20272824 | TAKIKARD® 6 MG/2 ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | ADENOSINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ningún ensayo clínico ni publicación, y el mecanismo conocido de la adenosina (acción sobre el nodo AV) no respalda un beneficio en el bloqueo de rama. El puntaje alto podría deberse a un término de ontología obsoleto.

**Para avanzar se necesita:**
- Aclarar a qué concepto actual de trastorno de conducción corresponde el término obsoleto
- Obtener datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Descargar y analizar el prospecto en INVIMA para advertencias y contraindicaciones
- Revisar la literatura sobre adenosina en trastornos de conducción intraventricular, incluido su uso como sonda diagnóstica
- Evaluar el riesgo de empeoramiento de la conducción antes de considerar cualquier estudio

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

