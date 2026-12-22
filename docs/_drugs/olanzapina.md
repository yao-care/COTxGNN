---
layout: default
title: Olanzapina
parent: Solo Predicción del Modelo (L5)
nav_order: 620
evidence_level: L5
indication_count: 2
drugbank_id: DB00334
monitor_inn: "Olanzapine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
last_modified_at: 2026-12-22
description: "Olanzapina: nueva indicación predicha, Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) (nivel de evidencia L5). Indicación original: OLANZAPINA"
---

# Olanzapina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Olanzapina: Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## Resumen en Una Frase

Olanzapina es un antipsicótico atípico con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)**,
pero en los datos compilados para este informe hay **0 ensayos clínicos** y **0 publicaciones** que estudien directamente esta enfermedad. La predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | OLANZAPINA |
| Nueva Indicación Predicha | Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Olanzapina (traducción no oficial): «Se desconoce el mecanismo de acción de la olanzapina en las indicaciones enumeradas. Sin embargo, la eficacia de la olanzapina en la esquizofrenia podría estar mediada por una combinación de antagonismo de los receptores de dopamina y de serotonina tipo 2 (5HT 2 ).» Texto original en inglés: "The mechanism of action of olanzapine, in the listed indications, is unclear. However, the efficacy of olanzapine in schizophrenia could be mediated through a combination of dopamine and serotonin type 2 (5HT 2 ) antagonism." ([DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c), versión del 2026-10-26; consultado el 2026-12-21). Por eso no es posible describir un vínculo mecanístico concreto entre el fármaco y la tortícolis paroxística benigna de la infancia. Tampoco se dispone de un análisis de similitud entre esta enfermedad y la indicación original del fármaco.

La tortícolis paroxística benigna de la infancia es un trastorno episódico de la infancia temprana, caracterizado por episodios recurrentes de inclinación de la cabeza. El puntaje de 0.9954 refleja únicamente la señal del modelo TxGNN. No sustituye la evidencia clínica ni experimental.

Para sustentar la hipótesis habría que completar primero el mecanismo de acción y evaluar si este es plausible en una enfermedad que afecta a lactantes.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19947426 | PROLANZ® 5 MG | TABLETA RECUBIERTA | OLANZAPINA | Vigente |
| 19968710 | PROLANZ® FAST 10 MG | TABLETA DISPERSABLE | OLANZAPINA | Vigente |
| 19968711 | PROLANZ FAST5 MG | TABLETA DISPERSABLE | OLANZAPINA | Vigente |
| 19974414 | OLANZAPINA 5 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | OLANZAPINA | Vigente |
| 19974415 | OLANZAPINA10 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | OLANZAPINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

Olanzapina se encuentra **comercializada** en Colombia, con registros sanitarios vigentes de productos de un solo principio activo. La lista de registros recopilada puede ser parcial. Las presentaciones registradas incluyen:

- Tabletas orales (simples y recubiertas)
- Tabletas dispersables (orodispersables)
- Polvo liofilizado para reconstituir a solución inyectable

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para tortícolis paroxística benigna de la infancia (puntaje 0.9954) no cuenta con ensayos clínicos ni publicaciones que estudien directamente la enfermedad, por lo que el nivel de evidencia es L5. Además, faltan los datos de mecanismo de acción y de seguridad, y la población afectada son lactantes.

Otra predicción del modelo (agorafobia, puntaje 0.9947) sí cuenta con literatura asociada. Se trata de una predicción distinta y no modifica la decisión sobre la indicación principal.

**Para avanzar se necesita:**
- Datos del mecanismo de acción para analizar un vínculo mecanístico con la enfermedad
- Advertencias y contraindicaciones del prospecto, que hoy no están disponibles
- Revisión de la literatura y de registros de ensayos sobre la enfermedad predicha
- Evaluación de la seguridad y la pertinencia en población pediátrica de edad muy temprana
- Revisión por parte de especialistas en neurología pediátrica antes de cualquier decisión de continuar

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

