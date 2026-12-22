---
layout: default
title: Doravirina
parent: Solo Predicción del Modelo (L5)
nav_order: 297
evidence_level: L5
indication_count: 3
drugbank_id: DB12301
monitor_inn: "Doravirine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Doravirina: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5)."
---

# Doravirina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Doravirina: Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Doravirina es un inhibidor no nucleósido de la transcriptasa inversa del VIH-1.
El modelo TxGNN predice que podría ser efectivo para la **síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LAMIVUDINA. TENOFOVIR DISOPROXILO Y DORAVIRINA; DORAVIRINA |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Doravirina (traducción no oficial): «La doravirina es un fármaco antirretroviral. […] La doravirina es un inhibidor no nucleosídico de la transcriptasa inversa del VIH-1 de tipo piridinona, e inhibe la replicación del VIH-1 mediante la inhibición no competitiva de la transcriptasa inversa (RT) del VIH-1. La concentración inhibitoria al 50 % (IC 50 ) de la doravirina para la polimerización del ADN dependiente de ARN de la RT recombinante del VIH-1 de tipo salvaje en un ensayo bioquímico fue de 12,2±2,0 nM (n=3).» Texto original en inglés: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), versión del 2026-07-09; consultado el 2026-12-21). Según la información conocida, doravirina es un inhibidor no nucleósido de la transcriptasa inversa (NNRTI) con actividad frente a la transcriptasa inversa del VIH-1.

El virus de la inmunodeficiencia felina (VIF) es un lentivirus emparentado con el VIH, lo que explica en parte por qué el modelo asocia ambas enfermedades por similitud. Sin embargo, los NNRTI por lo general carecen de actividad contra el VIF debido a diferencias estructurales en el bolsillo de unión de la transcriptasa inversa, por lo que la plausibilidad mecanística es limitada.

El puntaje alto es una predicción computacional basada en la similitud entre enfermedades, sin datos preclínicos ni clínicos que la respalden. Además, doravirina es un medicamento de uso humano, por lo que la relevancia traslacional de una indicación veterinaria es reducida.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20160000 | DELSTRIGO®TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | LAMIVUDINA. TENOFOVIR DISOPROXILO Y DORAVIRINA | Vigente |
| 20178856 | PIFELTRO 100MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | DORAVIRINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, literatura directa y datos preclínicos, y el mecanismo es poco plausible porque los NNRTI generalmente no son activos contra el VIF. Es una indicación veterinaria con relevancia traslacional limitada.

**Para avanzar se necesita:**
- Datos in vitro que demuestren actividad de doravirina frente a la transcriptasa inversa del VIF
- Datos detallados del mecanismo de acción (MOA)
- Información de seguridad del prospecto de INVIMA (advertencias y contraindicaciones)
- Evaluación de la pertinencia de una indicación veterinaria para un fármaco de uso humano

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

