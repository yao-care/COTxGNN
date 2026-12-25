---
layout: default
title: Mepolizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 429
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Mepolizumab: nueva indicación predicha, Trombocitopenia por destrucción inmune (nivel de evidencia L5). Indicación original: No especificada en el registro sanitario (el texto solo indica \"Mepol…"
monitor_inn: "MEPOLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
---

# Mepolizumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Mepolizumab: De Indicación Original (no especificada en el registro) a Trombocitopenia por Destrucción Inmune
{: .text-alpha }

## Resumen en Una Frase

Mepolizumab es un anticuerpo monoclonal anti-IL-5 que figura en los datos del INVIMA como Nucala®; el registro sanitario disponible no detalla la indicación aprobada (solo repite el nombre del principio activo).
El modelo TxGNN predice que podría ser efectivo para **trombocitopenia por destrucción inmune**, pero no hay ensayos clínicos registrados y solo existe **1 publicación** (un reporte de caso) con relación indirecta.
La predicción es, por ahora, una señal computacional con evidencia muy limitada.

<!-- review:begin co-lic-20261201s-mepolizumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Mepolizumab es un anticuerpo monoclonal anti-IL-5 comercializado en Colombia como Nucala®; el registro sanitario disponible no detalla la indicación aprobada (solo repite el nombre del principio activo)." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-mepolizumab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro sanitario (el texto solo indica "Mepolizumab") |
| Nueva Indicación Predicha | Trombocitopenia por destrucción inmune |
| Puntaje de Predicción TxGNN | 0.9966 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Mepolizumab es un anticuerpo monoclonal dirigido contra la interleucina-5 (IL-5), una citocina clave para la maduración y supervivencia de los eosinófilos, por lo que reduce su número. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta descripción se basa en el conocimiento general del fármaco.

La única publicación vinculada describe un caso de diátesis inmune hipereosinofílica resistente a esteroides que se resolvió con mepolizumab, junto con una mejoría de una microangiopatía trombótica mixta. Esto sugiere que, cuando una citopenia inmunomediada es impulsada por una desregulación eosinofílica, el bloqueo de IL-5 podría ayudar.

Sin embargo, esta es evidencia indirecta. En la trombocitopenia inmune primaria los eosinófilos no son un factor causal establecido, y el puntaje alto de TxGNN (0.9966) es únicamente una predicción computacional. La plausibilidad mecanística es limitada y especulativa.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | Reporte de caso | Blood Cells, Molecules & Diseases | Un síndrome inmune hipereosinofílico resistente a esteroides se resolvió con mepolizumab, con mejoría concomitante de una microangiopatía trombótica mixta. No es evidencia directa en trombocitopenia inmune primaria. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20188045 | NUCALA® 100MG/ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | MEPOLIZUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-mepolizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mepolizumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A | 1 |
| Descripción ATC | MEPOLIZUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mepolizumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en la consulta realizada.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un puntaje computacional y un reporte de caso con relación indirecta; no hay ensayos clínicos. Además, no se dispone de información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-mepolizumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y no se dispone de información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mepolizumab-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), requisito previo para cualquier evaluación de seguridad
- Confirmar la indicación aprobada y el mecanismo de acción detallado desde fuentes como DrugBank
- Buscar evidencia clínica directa en trombocitopenia inmune, o identificar subgrupos con componente eosinofílico donde el bloqueo de IL-5 tenga sentido
- Aclarar la situación regulatoria y la disponibilidad del producto en Colombia
- Evaluar la compatibilidad de vía de administración y la relación con la indicación original, hoy pendientes

<!-- review:begin co-lic-20261105-mepolizumab-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria y la disponibilidad del producto en Colombia, dado que el registro está cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mepolizumab-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado como Nucala®“ → figura en los datos del INVIMA como Nucala® | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

