---
layout: default
title: Buprenorfina
parent: Solo Predicción del Modelo (L5)
nav_order: 139
evidence_level: L5
indication_count: 6
drugbank_id: DB00921
monitor_inn: "Buprenorphine"
predicted_indications: ["acute intermittent porphyria", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "continuous spikes and waves during sleep", "benign shuddering attacks", "extrapyramidal and movement disease"]
last_modified_at: 2026-12-22
description: "Buprenorfina: nueva indicación predicha, porfiria aguda intermitente (acute intermittent porphyria) (nivel de evidencia L5). Indicación original: BUPRENORFINA"
---

# Buprenorfina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Buprenorfina: porfiria aguda intermitente (acute intermittent porphyria)
{: .text-alpha }

## Resumen en Una Frase

Buprenorfina es un analgésico opioide, agonista parcial del receptor mu y antagonista del receptor kappa, que en Colombia se comercializa en parches transdérmicos.
El modelo TxGNN predice que podría ser efectivo para **porfiria aguda intermitente (acute intermittent porphyria)**, pero no hay ensayos clínicos y solo existe **1 publicación** (un reporte de caso de manejo anestésico de 1993), que no evalúa el tratamiento de la enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | BUPRENORFINA |
| Nueva Indicación Predicha | porfiria aguda intermitente (acute intermittent porphyria) |
| Puntaje de Predicción TxGNN | 0.9941 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este reporte no incluyen información detallada sobre el mecanismo de acción. Según el conocimiento farmacológico general, la buprenorfina actúa como agonista parcial del receptor opioide mu y antagonista del receptor kappa. No se conoce que tenga efecto sobre la biosíntesis del grupo hemo, que es la vía alterada en la porfiria aguda intermitente.

No se identifica un vínculo mecanístico claro entre el fármaco y la enfermedad. La única publicación disponible es un reporte de caso sobre el manejo anestésico de una paciente con porfiria. Trata del uso seguro de fármacos durante una cirugía, no del tratamiento de la enfermedad. Su relevancia, en todo caso, se refiere a la analgesia segura en porfiria y no a eficacia terapéutica.

El puntaje alto del modelo (0,9941) probablemente refleja un artefacto de propagación en el modelo y no una señal farmacológica real. Como ningún estudio citado evalúa directamente la buprenorfina como tratamiento de esta enfermedad, el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8301837](https://pubmed.ncbi.nlm.nih.gov/8301837/) | 1993 | Reporte de caso | Masui (Revista japonesa de anestesiología) | Manejo anestésico de una mujer de 40 años con sospecha de porfiria aguda intermitente, operada por un tumor ovárico maligno antes de recibir los resultados de laboratorio. No evalúa tratamiento de la porfiria. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19967651 | TRANSTEC® 35 MCG/ H | SOLUCION PARA USO TRANSDERMICO(PARCHE) | BUPRENORFINA | Vigente |
| 19967652 | TRANSTEC® 52.5 MCG/H | SOLUCION PARA USO TRANSDERMICO(PARCHE) | BUPRENORFINA | Vigente |
| 19967654 | TRANSTEC® 70 MCG / H | SOLUCION PARA USO TRANSDERMICO(PARCHE) | BUPRENORFINA | Vigente |
| 20076277 | NORSPAN® 7 (20MCG/H) | SOLUCION PARA USO TRANSDERMICO(PARCHE) | BUPRENORFINA | Vigente |
| 20081185 | NORSPAN® 7(10MCG/H) | SOLUCION PARA USO TRANSDERMICO(PARCHE) | BUPRENORFINA | Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-buprenorfina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Buprenorfina los datos contienen 6 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA USO TRANSDERMICO(PARCHE) | 5 |
| Titular del registro | GRUNENTHAL GMBH. | 3 |
| Titular del registro | GRUNENTHAL COLOMBIANA S.A. | 2 |
| Descripción ATC | BUPRENORFINA | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-buprenorfina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo y en un reporte de caso que no evalúa eficacia. No hay un mecanismo plausible que vincule la buprenorfina con la porfiria aguda intermitente.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de su posible relación con la vía del hemo
- Estudios preclínicos o clínicos que evalúen directamente la buprenorfina como tratamiento de la porfiria aguda intermitente
- Información de seguridad del prospecto de INVIMA (advertencias y contraindicaciones), incluida la seguridad del fármaco en pacientes con porfiria

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

