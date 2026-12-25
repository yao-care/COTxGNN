---
layout: default
title: Famotidine
parent: Solo Predicción del Modelo (L5)
nav_order: 277
evidence_level: L5
indication_count: 4
monitor_inn: "Famotidine"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
last_modified_at: 2026-11-24
description: "Famotidine: nueva indicación predicha, obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). Indicación original: FAMOTIDINA"
---

# Famotidine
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

## Famotidina: antagonista de los receptores H2 de histamina → obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Famotidina es un antagonista de los receptores H2 de histamina, utilizado para reducir la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil para **obstrucción duodenal (duodenal obstruction)**, pero actualmente **no hay ensayos clínicos** y solo hay **2 publicaciones** (dos reportes de caso) que no demuestran eficacia de la famotidina en esta condición.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FAMOTIDINA |
| Nueva Indicación Predicha | obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0,9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Famotidina actúa bloqueando el receptor H2 de histamina (gen HRH2), con lo que disminuye la producción de ácido gástrico. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción; la información farmacológica disponible confirma el receptor H2 como diana y su uso en úlceras gástricas y duodenales, reflujo gastroesofágico y estados de hipersecreción ácida.

Sin embargo, no se identifica un vínculo mecanístico plausible con la obstrucción duodenal. Esta es un problema mecánico o estructural que se trata con cirugía o endoscopia; la supresión ácida, como mucho, sería un complemento. Las dos publicaciones recuperadas (una sobre úlcera marginal gigante y otra sobre cirugía por compromiso duodenal en enfermedad de Crohn) no constituyen evidencia de eficacia de la famotidina.

El puntaje alto del modelo parece reflejar la cercanía en la red con la enfermedad ulcerosa más que evidencia clínica. Por ello, esta predicción debe considerarse solo una hipótesis del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Reporte de caso | Surgical Endoscopy | Úlcera marginal gigante como complicación de la gastroenterostomía; no evalúa famotidina |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Reporte de caso | Surgery Today | Tratamiento quirúrgico de compromiso duodenal por enfermedad de Crohn con obstrucción de salida gástrica; no evalúa famotidina |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19959810 | GASTRUM® 10 MG TABLETA | TABLETA | FAMOTIDINA | Vigente |
| 20249950 | FAMOTIDINA 40 MG | TABLETA RECUBIERTA | FAMOTIDINA | Vigente |
| 20249954 | PEPTOFAN® 40 MG | TABLETA RECUBIERTA | FAMOTIDINA | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-famotidine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-famotidine-1 -->

<!-- review:begin co-lf-20261225-famotidine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Famotidine los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 1 |
| Titular del registro | LABORATORIOS MK S.A.S. | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Descripción ATC | FAMOTIDINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-famotidine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología**: los datos registran la unión de famotidina al receptor H2 (HRH2) y al receptor del gusto amargo TAS2R31; no se dispone de interacciones con otros fármacos clasificadas por nivel de gravedad.

Para información sobre advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen la famotidina en obstrucción duodenal, y no se identifica un vínculo mecanístico plausible; el puntaje del modelo (0,9999) no está respaldado por evidencia clínica.

**Para avanzar se necesita:**
- Evidencia clínica o preclínica que estudie directamente la famotidina en obstrucción duodenal
- Una justificación mecanística que vaya más allá de la supresión ácida
- Datos de seguridad del prospecto (advertencias y contraindicaciones) de los registros de INVIMA
- Datos detallados del mecanismo de acción

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "La lista de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

