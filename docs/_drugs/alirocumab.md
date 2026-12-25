---
layout: default
title: Alirocumab
parent: Solo Predicción del Modelo (L5)
nav_order: 37
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Alirocumab: nueva indicación predicha, Ictiosis ligada al X sin deficiencia de esteroide sulfatasa (nivel de evidencia L5). Indicación original: ALIROCUMAB"
monitor_inn: "ALIROCUMAB"
predicted_indications: ["ichthyosis, X-linked, without steroid sulfatase deficiency", "disorder of other vitamins and cofactors metabolism and transport", "xanthomatosis (disease)", "46,XY disorder of sexual development due to dihydrotestosterone backdoor pathway biosynthesis defect", "cholesterol catabolic process disease", "46,XY disorder of sex development due to a cholesterol synthesis defect", "dappled diaphyseal dysplasia", "neutral lipid storage disease", "3-hydroxyacyl-CoA dehydrogenase deficiency", "spastic paraplegia-optic atrophy-neuropathy and spastic paraplegia-optic atrophy-neuropathy-related disorder"]
---

# Alirocumab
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

## Alirocumab: De Alirocumab (indicación sin especificar en el registro) a Ictiosis ligada al X sin deficiencia de esteroide sulfatasa
{: .text-alpha }

## Resumen en Una Frase

Alirocumab es un anticuerpo monoclonal contra PCSK9, comercializado en Colombia como Praluent®. Su registro sanitario solo indica el nombre del principio activo, y en la práctica se usa para reducir el colesterol LDL.
El modelo TxGNN predice que podría ser efectivo para **ictiosis ligada al X sin deficiencia de esteroide sulfatasa**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción específica; se trata únicamente de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ALIROCUMAB (el registro no detalla la indicación; según la literatura, hipercolesterolemia y enfermedad cardiovascular aterosclerótica) |
| Nueva Indicación Predicha | Ictiosis ligada al X sin deficiencia de esteroide sulfatasa |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Alirocumab (traducción no oficial): «Alirocumab es un anticuerpo monoclonal humano que se une a la proproteína convertasa subtilisina/kexina tipo 9 (PCSK9). PCSK9 se une a los receptores de lipoproteínas de baja densidad (LDL) (LDLR) en la superficie de los hepatocitos para promover la degradación de los LDLR en el hígado.» Texto original en inglés: "Alirocumab is a human monoclonal antibody that binds to proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein (LDL) receptors (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172), versión del 2026-07-16; consultado el 2026-11-19). Según la información conocida, alirocumab es un anticuerpo monoclonal humano que se une a PCSK9 (proproteína convertasa subtilisina/kexina tipo 9). Con ello aumenta la disponibilidad de receptores de LDL en el hígado y reduce el colesterol LDL circulante. Su eficacia en hipercolesterolemia y en la reducción de eventos cardiovasculares está bien documentada.

Para la ictiosis ligada al X, **no se identifica un vínculo mecanístico claro**. Esta enfermedad se relaciona con una alteración en la vía del sulfato de colesterol y la esteroide sulfatasa en los lípidos de la barrera cutánea. La inhibición de PCSK9 reduce el LDL-C circulante, pero no tiene un papel establecido en el manejo epidérmico del sulfato de colesterol.

El puntaje alto (0.9943) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No debe interpretarse como evidencia de eficacia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-alirocumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Alirocumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01663402](https://clinicaltrials.gov/study/NCT01663402) | ODYSSEY Outcomes: Evaluation of Cardiovascular Outcomes After an Acute Coronary Syndrome During Treatment With Alirocumab | Phase 3 | Completed | 18924 | Investigational Site Number 170006 · Investigational Site Number 170003 · Investigational Site Number 170011 y 14 centro(s) más | 2012-10 – 2018-01-23 |
| [NCT01507831](https://clinicaltrials.gov/study/NCT01507831) | Long-term Safety and Tolerability of Alirocumab (SAR236553/REGN727) Versus Placebo on Top of Lipid-Modifying Therapy in High Cardiovascular Risk Patie… | Phase 3 | Completed | 2341 | Investigational Site Number 170004 · Investigational Site Number 170005 · Investigational Site Number 170008 y 2 centro(s) más | 2012-01 – 2014-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-alirocumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20097020 | PRALUENT®150MG/ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | ALIROCUMAB | Vigente |
| 20117604 | PRALUENT® 75MG/ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | ALIROCUMAB | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-alirocumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Alirocumab los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | SANOFI AVENTIS DE COLOMBIA S.A | 1 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 1 |
| Descripción ATC | ALIROCUMAB | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-alirocumab-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas:** la consulta se completó y registró una sola entrada, de naturaleza farmacológica y no una interacción con otro medicamento: el objetivo molecular de alirocumab, PCSK9. No se reportan interacciones clínicas con otros fármacos.
- Un análisis agrupado de seguridad del estudio ODYSSEY OUTCOMES (47 296 pacientes-año de observación; PMID 38658193) está disponible en la literatura general de alirocumab, aunque no corresponde a la indicación predicha.

No se dispone de advertencias ni contraindicaciones del prospecto en los datos compilados. Consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para ictiosis ligada al X carece de ensayos clínicos, de literatura y de un vínculo mecanístico plausible; el puntaje del modelo es el único respaldo.

<!-- review:begin co-lic-20261105-alirocumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para ictiosis ligada al X carece de ensayos clínicos, de literatura y de un vínculo mecanístico plausible; el puntaje del modelo es el único respaldo. Además, el fármaco no tiene registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-alirocumab-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA para revisar advertencias y contraindicaciones.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar estudios preclínicos o de mecanismo que justifiquen un vínculo entre PCSK9 y el metabolismo del sulfato de colesterol en la piel.
- Aclarar el estado regulatorio.

<!-- review:begin co-lic-20261105-alirocumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar el estado regulatorio, dado que ambos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-alirocumab-2 -->

---

### Nota sobre otras predicciones evaluadas

Entre las demás predicciones, la que cuenta con más respaldo es **"enfermedad del proceso catabólico del colesterol"**. Tiene literatura abundante (revisiones de terapias dirigidas a PCSK9, resultados del estudio ODYSSEY OUTCOMES y un análisis de seguridad), pero corresponde esencialmente al uso ya aprobado del fármaco para reducir lípidos y no a un reposicionamiento genuino. Por ello, su nivel L1 se basa en citas de literatura y no se pudo verificar de forma independiente. La predicción de **xantomatosis** tiene solo dos reportes de caso (nivel L4) y no demuestra regresión de xantomas con alirocumab. Para el defecto de síntesis de colesterol (46,XY), existe una posible preocupación de seguridad, ya que reducir el LDL-C podría ser contraproducente en un estado de déficit de colesterol.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el fármaco no tiene registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que ambos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

