---
layout: default
title: Fenoterol
parent: Solo Predicción del Modelo (L5)
nav_order: 280
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fenoterol: nueva indicación predicha, Atrofia multisistémica (nivel de evidencia L5). Indicación original: Fenoterol + bromuro de ipratropio"
monitor_inn: "fenoterol"
predicted_indications: ["multiple system atrophy", "postural orthostatic tachycardia syndrome", "variably protease-sensitive prionopathy", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "sinoatrial block", "sinoatrial node disease"]
---

# Fenoterol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Fenoterol: De Enfermedad Obstructiva de la Vía Aérea a Atrofia Multisistémica
{: .text-alpha }

## Resumen en Una Frase

Fenoterol es un agonista beta-2 adrenérgico, utilizado originalmente (solo o combinado con bromuro de ipratropio) para enfermedades obstructivas de la vía aérea.
El modelo TxGNN predice que podría ser efectivo para **atrofia multisistémica**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; es solo una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Fenoterol + bromuro de ipratropio |
| Nueva Indicación Predicha | Atrofia multisistémica |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción. Según la información conocida, fenoterol es un agonista de los receptores beta-adrenérgicos (la farmacología registrada muestra interacción con los receptores β1, β2 y β3), con uso como broncodilatador y, en algunos países, para inhibir el parto prematuro. Su eficacia en la obstrucción de la vía aérea es conocida.

Sin embargo, la relación con la atrofia multisistémica (AMS) es débil. En la AMS, la falla autonómica con hipotensión ortostática es una característica central, y la vasodilatación periférica mediada por beta-2 tendería a empeorar, y no a aliviar, la hipotensión. No existe un fundamento mecanístico que respalde un efecto modificador de la enfermedad.

El alto puntaje de TxGNN debe interpretarse con cautela: es una asociación computacional sin ensayos ni literatura de apoyo y, en la dirección terapéutica, biológicamente poco plausible.

### Otras predicciones del modelo (todas L5, Hold)

| Enfermedad predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Síndrome de taquicardia postural ortostática | 0.9961 | La vasodilatación y la taquicardia refleja probablemente agravarían los síntomas |
| Prionopatía variablemente sensible a proteasa | 0.9954 | Sin vínculo mecanístico identificable; probable artefacto de la red |
| Glaucoma de ángulo abierto | 0.9943 | Mecanismo parcialmente plausible (dinámica del humor acuoso), sin evidencia oftálmica |
| Enfermedad de Raynaud | 0.9941 | Vasodilatación conceptualmente relevante, pero efecto periférico limitado a dosis inhaladas; hay alternativas mejor respaldadas |
| Glaucoma hereditario primario | 0.9937 | Origen estructural del desarrollo, poco probable que responda |
| Bloqueo sinoauricular | 0.9935 | El riesgo proarrítmico supera el beneficio especulativo |
| Enfermedad del nodo sinoauricular | 0.9925 | No es terapia estándar; riesgo proarrítmico |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931241 | BERODUAL® HFA | SOLUCION PARA INHALACION | FENOTEROL +BROMURO DE IPRATROPIO | Vigente |
| 19952369 | PULBRONC NFNIÑOS | JARABE | FENOTEROL Y OTROS FARMACOS PARA ENFERMEDAD OBSTRUCTIVA DE LA VIA AEREA | Vigente |
| 54889 | BERODUAL® SOLUCION. | SOLUCION PARA INHALACION | FENOTEROL +BROMURO DE IPRATROPIO | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-fenoterol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Fenoterol los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA INHALACION | 2 |
| Forma farmacéutica | JARABE | 1 |
| Titular del registro | BOEHRINGER INGELHEIM INTERNATIONAL GMBH | 1 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | BOEHRINGER INGELHEIM INTERNATIONAL GMBH. | 1 |
| Descripción ATC | FENOTEROL +BROMURO DE IPRATROPIO | 2 |
| Descripción ATC | FENOTEROL Y OTROS FARMACOS PARA ENFERMEDAD OBSTRUCTIVA DE LA VIA AEREA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-fenoterol-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología de receptores**: fenoterol actúa sobre los receptores β1-adrenérgico (ADRB1), β2-adrenérgico (ADRB2) y β3-adrenérgico (ADRB3). La actividad sobre β1 es relevante para los efectos cardíacos.
- **Riesgo cardiovascular**: según el análisis de las predicciones, los efectos cardíacos de fenoterol (taquiarritmia, isquemia) constituyen una preocupación de seguridad, en especial en las indicaciones cardiovasculares predichas.

No se dispone de datos de advertencias ni contraindicaciones del prospecto. Consultar el prospecto para esa información.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para atrofia multisistémica (y para las demás indicaciones propuestas) se basa solo en el modelo, sin ensayos ni literatura, y el mecanismo beta-2 agonista es contrario al beneficio esperado (podría empeorar la hipotensión ortostatica).

<!-- review:begin co-lic-20261105-fenoterol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para atrofia multisistémica (y para las demás indicaciones propuestas) se basa solo en el modelo, sin ensayos ni literatura, y el mecanismo beta-2 agonista es contrario al beneficio esperado (podría empeorar la hipotensión ortostatica). Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fenoterol-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto en INVIMA (advertencias y contraindicaciones), que es un vacío bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de la literatura y de registros de ensayos para confirmar la ausencia de evidencia.
- Evaluar la viabilidad regulatoria y de vía de administración, dado que el medicamento está comercializado y cuenta con 3 licencias vigentes.
- Si se continúa, priorizar indicaciones con mejor plausibilidad mecanística (por ejemplo, glaucoma de ángulo abierto) mediante estudios preclínicos antes de cualquier evaluación clínica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

