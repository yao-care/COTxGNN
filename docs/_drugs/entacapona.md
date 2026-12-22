---
layout: default
title: Entacapona
parent: Solo Predicción del Modelo (L5)
nav_order: 324
evidence_level: L5
indication_count: 10
drugbank_id: DB00494
monitor_inn: "Entacapone"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
last_modified_at: 2026-12-22
description: "Entacapona: nueva indicación predicha, PLA2G6-associated neurodegeneration (nivel de evidencia L5). Indicación original: LEVODOPA E INHIBIDOR DE DECARBOXILASA"
---

# Entacapona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Entacapona: PLA2G6-associated neurodegeneration
{: .text-alpha }

## Resumen en Una Frase

Entacapona es un inhibidor de la enzima COMT que se utiliza junto con levodopa y un inhibidor de la descarboxilasa.
El modelo TxGNN predice que podría ser efectivo para **Neurodegeneración asociada a PLA2G6 (PLA2G6-associated neurodegeneration)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es solo una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LEVODOPA E INHIBIDOR DE DECARBOXILASA; LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT |
| Nueva Indicación Predicha | PLA2G6-associated neurodegeneration |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Entacapona (traducción no oficial): «La entacapona es un inhibidor selectivo y reversible de la COMT. En los mamíferos, la COMT está distribuida en diversos órganos, con las actividades más altas en el hígado y el riñón. La COMT también se encuentra en el corazón, el pulmón, los músculos liso y esquelético, el tracto intestinal, los órganos reproductores, diversas glándulas, el tejido adiposo, la piel, las células sanguíneas y los tejidos neuronales, especialmente en las células gliales.» Texto original en inglés: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), versión del 2026-02-16; consultado el 2026-12-21). Según la información conocida, la entacapona pertenece a la clase de los inhibidores de la catecol-O-metiltransferasa (COMT), que prolongan la acción de la levodopa al reducir su degradación periférica.

La neurodegeneración asociada a PLA2G6 incluye fenotipos de distonía y parkinsonismo. Por ello, un vínculo dopaminérgico es biológicamente plausible: si la levodopa aporta algún beneficio en estos síntomas, inhibir la COMT podría prolongar su efecto.

Este razonamiento es solo una hipótesis. No existe ningún ensayo clínico ni publicación en los datos compilados que estudie esta enfermedad con entacapona, por lo que el puntaje del modelo no puede interpretarse como evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Todos corresponden a productos que combinan levodopa, un inhibidor de la descarboxilasa y entacapona (inhibidor de la COMT).

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20147960 | LEVOCAPONE 50/12.5/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA E INHIBIDOR DE DECARBOXILASA | Vigente |
| 20148063 | LEVOCAPONE 200/50/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20149316 | LEVOCAPONE (100/25/200) TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20149322 | LEVOCAPONE 150/37.5/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20165956 | CARLEVEN® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo TxGNN (nivel de evidencia L5), sin ensayos clínicos ni publicaciones que estudien esta enfermedad. El vínculo dopaminérgico es plausible, pero no está respaldado por datos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la entacapona
- Revisión de la literatura sobre el uso de levodopa y de inhibidores de la COMT en la neurodegeneración asociada a PLA2G6
- Información de seguridad del prospecto autorizado (advertencias y contraindicaciones)
- Evidencia preclínica o clínica que estudie directamente esta enfermedad antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

