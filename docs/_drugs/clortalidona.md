---
layout: default
title: Clortalidona
parent: Solo Predicción del Modelo (L5)
nav_order: 217
evidence_level: L5
indication_count: 9
drugbank_id: DB00310
monitor_inn: "Chlorthalidone"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "acute pulmonary heart disease", "congenital hypotrichosis milia"]
last_modified_at: 2026-12-22
description: "Clortalidona: nueva indicación predicha, Glaucoma hereditario primario (primary hereditary glaucoma) (nivel de evidencia L5). Indicación original: CLORTALIDONA"
---

# Clortalidona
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

## Clortalidona: Glaucoma hereditario primario (primary hereditary glaucoma)
{: .text-alpha }

## Resumen en Una Frase

Clortalidona es un diurético de tipo tiazida que inhibe el cotransportador Na+/Cl-, y cuenta con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **glaucoma hereditario primario (primary hereditary glaucoma)**.
Actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección: es una predicción basada solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CLORTALIDONA; VALSARTAN Y DIURETICOS; CLORTALIDONA Y AGENTES AHORRADORES DE POTASIO |
| Nueva Indicación Predicha | Glaucoma hereditario primario (primary hereditary glaucoma) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 15 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 15) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clortalidona (traducción no oficial): «La clortalidona es un diurético oral de acción prolongada con actividad antihipertensiva. Los efectos diuréticos de la clortalidona y de los diuréticos benzotiadiazínicos (tiazídicos) parecen surgir de mecanismos similares, y el efecto máximo de la clortalidona y el de las tiazidas parecen ser similares.» Texto original en inglés: "Chlorthalidone is a long-acting oral diuretic with antihypertensive activity. The diuretic effects of chlorthalidone and the benzothiadiazine (thiazide) diuretics appear to arise from similar mechanisms and the maximal effect of chlorthalidone and the thiazides appear to be similar." ([DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15), versión del 2026-06-25; consultado el 2026-12-22). Según la información conocida, la clortalidona es un diurético tipo tiazida que inhibe el cotransportador Na+/Cl- en el túbulo renal, con efecto natriurético y reductor de la presión arterial.

El vínculo con el glaucoma es débil e hipotético. Una posibilidad sería un efecto modesto sobre la dinámica del humor acuoso o la presión intraocular, mediante una inhibición leve de la anhidrasa carbónica, una propiedad secundaria que se atribuye a algunos agentes de este tipo. Sin embargo, no hay datos que lo respalden.

Además, el glaucoma hereditario primario tiene una base genética (por ejemplo, CYP1B1, MYOC) que un diurético no abordaría. El puntaje alto del modelo debe interpretarse con cautela, ya que no equivale a evidencia biológica ni clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

La clortalidona está comercializada en Colombia. A continuación se muestran los principales registros sanitarios (de un total de 16 en los datos locales).

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20061696 | HIDROTEN® 12.5 MG TABLETAS | TABLETA | CLORTALIDONA | Vigente |
| 20061697 | HIDROTEN ® 25 MG TABLETAS | TABLETA | CLORTALIDONA | Vigente |
| 20066918 | BRASARTAN® CTDN 80/25 MG | TABLETA RECUBIERTA | VALSARTAN Y DIURETICOS | Vigente |
| 20077311 | BRASARTAN® CTDN TABLETA RECUBIERTA | TABLETA | VALSARTAN Y DIURETICOS | Vigente |
| 20079037 | BRASARTAN® CTDN 160/25 MG | TABLETA RECUBIERTA | VALSARTAN Y DIURETICOS | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para glaucoma hereditario primario se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura. Además, la causa genética de la enfermedad no se aborda con un diurético, por lo que no hay un fundamento biológico sólido.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) y evidencia preclínica de un efecto sobre la presión intraocular o el humor acuoso
- Estudios clínicos o de literatura que investiguen directamente la clortalidona en glaucoma
- Información de seguridad del prospecto (advertencias y contraindicaciones), actualmente no disponible en los datos compilados

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

