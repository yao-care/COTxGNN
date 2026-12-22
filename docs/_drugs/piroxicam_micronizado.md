---
layout: default
title: Piroxicam Micronizado
parent: Solo Predicción del Modelo (L5)
nav_order: 668
evidence_level: L5
indication_count: 10
drugbank_id: DB00554
monitor_inn: "Piroxicam"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis", "juvenile idiopathic arthritis"]
last_modified_at: 2026-12-22
description: "Piroxicam Micronizado: nueva indicación predicha, Síndrome de microftalmía colobomatosa-displasia rizomélica (colobomatous microphthalmia-rhizomelic dysplasia syndrome) (nivel de evidencia L5)."
---

# Piroxicam Micronizado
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

## Piroxicam Micronizado: Síndrome de microftalmía colobomatosa-displasia rizomélica (colobomatous microphthalmia-rhizomelic dysplasia syndrome)
{: .text-alpha }

## Resumen en Una Frase

Piroxicam micronizado es un antiinflamatorio no esteroideo (AINE) que inhibe las enzimas ciclooxigenasa. El modelo TxGNN predice que podría ser efectivo para **síndrome de microftalmía colobomatosa-displasia rizomélica (colobomatous microphthalmia-rhizomelic dysplasia syndrome)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PIROXICAM |
| Nueva Indicación Predicha | Síndrome de microftalmía colobomatosa-displasia rizomélica (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Piroxicam Micronizado (traducción no oficial): «El piroxicam tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción de Piroxicam Cápsulas, al igual que el de otros AINE, no se comprende por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Piroxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Piroxicam Capsules, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4), versión del 2026-09-29; consultado el 2026-12-21). Por conocimiento general, el piroxicam es un AINE que inhibe COX-1 y COX-2, con lo que reduce la síntesis de prostaglandinas y, con ello, la inflamación y el dolor.

Para la enfermedad predicha no se identificó un vínculo mecanístico. Se trata de un síndrome congénito del desarrollo, con malformación ocular y displasia esquelética, y la inhibición de COX no tiene un papel plausible en modificar esa alteración del desarrollo. El puntaje elevado del modelo no se acompaña de ningún estudio, por lo que debe interpretarse como un resultado computacional sin respaldo y probablemente un artefacto del modelo.

Nota: el puntaje exacto es 0,99996, que redondeado a cuatro decimales equivale a 1,0000.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

El piroxicam cuenta con al menos 20 registros sanitarios vigentes en Colombia (la lista puede ser parcial), todos de producto de un solo principio activo. Se presentan en cápsulas duras, gel tópico y solución inyectable.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1983645 | PIROXICAM 20 MG CAPSULAS | CAPSULA DURA | PIROXICAM | Vigente |
| 19934890 | OXIVATE® 20 MG. CAPSULAS | CAPSULA DURA | PIROXICAM | Vigente |
| 19941484 | OSTEOSAN CÁPSULAS | CAPSULA DURA | PIROXICAM | Vigente |
| 19954060 | STOPEN® CAPSULA 20 MG | CAPSULA DURA | PIROXICAM | Vigente |
| 19967376 | PIROXICAM 20 MG CAPSULAS | CAPSULA DURA | PIROXICAM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal carece de ensayos, literatura y vínculo mecanístico plausible. El nivel de evidencia es L5 y no hay base biológica que justifique avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Textos del prospecto con advertencias y contraindicaciones
- Evidencia preclínica o clínica que vincule la inhibición de COX con esta enfermedad
- Revisión de si el puntaje corresponde a un artefacto del modelo

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

