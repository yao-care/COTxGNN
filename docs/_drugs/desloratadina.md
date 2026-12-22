---
layout: default
title: Desloratadina
parent: Solo Predicción del Modelo (L5)
nav_order: 259
evidence_level: L5
indication_count: 4
drugbank_id: DB00967
monitor_inn: "Desloratadine"
predicted_indications: ["nasal cavity disease", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "rosacea conjunctivitis"]
last_modified_at: 2026-12-22
description: "Desloratadina: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). Indicación original: DESLORATADINA"
---

# Desloratadina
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

## Desloratadina: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Desloratadina es un antihistamínico H1 periférico selectivo, metabolito activo de la loratadina.
El modelo TxGNN predice que podría ser útil para **Enfermedad de la cavidad nasal (nasal cavity disease)**,
pero hasta ahora solo existen **2 publicaciones indirectas en modelos animales** y **ningún ensayo clínico** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DESLORATADINA; IBUPROFEN COMBINACIONES |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Desloratadina (traducción no oficial): «La desloratadina es un antagonista tricíclico de la histamina de acción prolongada con actividad antagonista selectiva de la histamina en el receptor H 1. Los datos de unión al receptor indican que, a una concentración de 2–3 ng/mL (7 nanomolar), la desloratadina muestra una interacción significativa con el receptor H 1 de histamina humano.» Texto original en inglés: "Desloratadine is a long-acting tricyclic histamine antagonist with selective H 1 -receptor histamine antagonist activity. Receptor binding data indicates that at a concentration of 2–3 ng/mL (7 nanomolar), desloratadine shows significant interaction with the human histamine H 1 -receptor." ([DailyMed: Clarinex (desloratadine) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c671342e-69a2-4ca5-abc2-8166ed4240d4), versión del 2026-08-25; consultado el 2026-12-21). Según la información conocida, la desloratadina es un antagonista selectivo de los receptores H1 de histamina a nivel periférico y el metabolito activo de la loratadina.

Al bloquear los receptores H1 se reduce la vasodilatación nasal, la permeabilidad vascular, el edema de la mucosa, los estornudos y la rinorrea mediados por histamina. Esto es biológicamente plausible en enfermedades de la cavidad nasal con componente alérgico o inflamatorio, como la rinitis alérgica.

Conviene advertir que esta predicción podría reflejar un uso ya existente y no un reposicionamiento genuino, dado que el fármaco está ampliamente comercializado en Colombia. Además, "enfermedad de la cavidad nasal" es una categoría amplia; la plausibilidad mecanística aplica sobre todo a las formas alérgicas.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30488351](https://pubmed.ncbi.nlm.nih.gov/30488351/) | 2019 | Estudio animal (rata) | Eur Arch Otorhinolaryngol | Efecto de hesperidina y timol en un modelo de rinitis alérgica inducida por ovoalbúmina; no evalúa desloratadina |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Estudio animal (felino) | Am J Rhinol Allergy | Loratadina y montelukast en combinación producen descongestión en un modelo felino de congestión nasal; compuesto relacionado, también se exploró pseudoefedrina con desloratadina |

Ambos estudios son preclínicos e indirectos: ninguno evalúa la desloratadina de forma directa en la enfermedad predicha en humanos. Por ello el nivel de evidencia se mantiene en L5.

## Información de Mercado en Colombia

Según los registros locales, la desloratadina está comercializada en Colombia, con al menos 20 registros sanitarios vigentes (la lista puede ser parcial). Se presentan en formas orales como tabletas recubiertas, tabletas, jarabe y solución oral.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19920537 | AERIUS® TABLETAS | TABLETA RECUBIERTA | DESLORATADINA | Vigente |
| 19922943 | DESALEX TABLETAS. | TABLETA RECUBIERTA | DESLORATADINA | Vigente |
| 19929010 | DESLORAN® TABLETAS RECUBIERTAS 5 MG | TABLETA RECUBIERTA | DESLORATADINA | Vigente |
| 19930372 | DESALEX ® JARABE | JARABE | DESLORATADINA | Vigente |
| 19934761 | DESLORAN® JARABE | JARABE | DESLORATADINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN alto, pero no cuenta con ensayos clínicos ni con estudios que evalúen directamente la desloratadina en esta enfermedad; solo hay modelos animales indirectos. Además, es probable que corresponda a un uso ya conocido y no a un reposicionamiento nuevo.

**Para avanzar se necesita:**
- Definir con precisión qué enfermedades específicas de la cavidad nasal se pretende abordar (por ejemplo, rinitis alérgica frente a otras formas no alérgicas).
- Revisar estudios clínicos y literatura que evalúen directamente la desloratadina en esa condición.
- Obtener los datos de mecanismo de acción y las advertencias y contraindicaciones del prospecto aprobado por INVIMA.
- Establecer si existe un valor diferencial frente al uso ya comercializado.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Clarinex (desloratadine) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c671342e-69a2-4ca5-abc2-8166ed4240d4) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

