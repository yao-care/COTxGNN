---
layout: default
title: Polatuzumab Vedotin
parent: Solo Predicción del Modelo (L5)
nav_order: 521
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Polatuzumab Vedotin: nueva indicación predicha, Carcinoma de mama HER2 positivo (nivel de evidencia L5). Indicación original: No especificada en el registro"
monitor_inn: "polatuzumab vedotin"
predicted_indications: ["HER2 positive breast carcinoma"]
---

# Polatuzumab Vedotin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Polatuzumab vedotin: De Indicación Original No Especificada a Carcinoma de Mama HER2 Positivo
{: .text-alpha }

## Resumen en Una Frase

Polatuzumab vedotin (marca POLIVY®) es un conjugado anticuerpo-fármaco registrado en Colombia, aunque el registro sanitario disponible no detalla su indicación original.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama HER2 positivo**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto registrado solo repite el nombre del principio activo) |
| Nueva Indicación Predicha | Carcinoma de mama HER2 positivo |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Polatuzumab vedotin es un conjugado anticuerpo-fármaco que se dirige a CD79b, un componente del receptor de células B, y libera el agente que interrumpe los microtúbulos monometil auristatina E (MMAE). Los datos compilados para este informe no incluyen el mecanismo de acción detallado, por lo que esta descripción se basa en conocimiento general del fármaco y no puede verificarse con los datos suministrados.

La relación con la nueva indicación es débil. CD79b no es un blanco reconocido en el carcinoma de mama HER2 positivo, por lo que el alto puntaje de TxGNN (0.9934) debe interpretarse solo como una predicción computacional. Un posible vínculo indirecto es que el MMAE se utiliza como carga citotóxica en otros conjugados anticuerpo-fármaco, y que las células de cáncer de mama son sensibles a agentes que actúan sobre los microtúbulos. Sin embargo, esto no respalda un mecanismo dirigido por CD79b.

No se aportó evidencia preclínica ni clínica que apoye la hipótesis, y la similitud con la indicación original queda pendiente de evaluación.

<!-- review:begin co-lic-20261105-polatuzumab_vedotin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario existente figura como cancelado (fabricante: F. Hoffmann-La Roche Ltd.), por lo que actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polatuzumab_vedotin-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20167788 | POLIVY® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | POLATUZUMAB VEDOTIN | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Conjugado anticuerpo-fármaco con carga citotóxica (MMAE, inhibidor de microtúbulos) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; en general, hemograma completo y función hepática |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-polatuzumab_vedotin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Polatuzumab Vedotin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | F. HOFFMANN-LA ROCHE LTD. | 1 |
| Descripción ATC | POLATUZUMAB VEDOTIN | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-polatuzumab_vedotin-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 131 interacciones potenciales. Entre las de nivel **Mayor** se encuentran:
- Claritromicina
- Cobicistat
- Deferiprona
- Samario (153Sm) lexidronam

Entre las de nivel **Moderado** se encuentran aprepitant, cimetidina, naltrexona, metronidazol, miconazol, rosuvastatina, simvastatina, tinidazol, clotrimazol, estroncio-89, ticagrelor, cloroquina, disulfiram, secnidazol, hidroxicloroquina y benznidazol.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (nivel L5), sin ensayos clínicos ni literatura. Además, el mecanismo dirigido a CD79b no se corresponde con el carcinoma de mama HER2 positivo.

<!-- review:begin co-lic-20261105-polatuzumab_vedotin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el mecanismo dirigido a CD79b no se corresponde con el carcinoma de mama HER2 positivo y el registro sanitario local está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polatuzumab_vedotin-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción desde DrugBank
- Prospecto de INVIMA con advertencias y contraindicaciones
- Evidencia preclínica que explore la actividad en líneas celulares de cáncer de mama HER2 positivo
- Revisión de literatura y de ensayos clínicos sobre conjugados con MMAE en cáncer de mama

<!-- review:begin co-lic-20261105-polatuzumab_vedotin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Revisión de literatura y de ensayos clínicos sobre conjugados con MMAE en cáncer de mama / Aclarar la indicación original y la situación regulatoria del registro cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polatuzumab_vedotin-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario existente figura como cancelado (fabricante: F. Hoffmann-La Roche Ltd.), por lo que actualmente no hay registros" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el registro sanitario local está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la indicación original y la situación regulatoria del registro cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

