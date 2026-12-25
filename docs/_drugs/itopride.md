---
layout: default
title: Itopride
parent: Solo Predicción del Modelo (L5)
nav_order: 360
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Itopride: nueva indicación predicha, Enfermedad de Crohn del intestino delgado (nivel de evidencia L5). Indicación original: Itoprida"
monitor_inn: "itopride"
predicted_indications: ["small bowel Crohn disease", "venous insufficiency (disease)", "achlorhydria", "hiatus hernia (disease)"]
---

# Itopride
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

## Itopride: De Itoprida (procinético) a Enfermedad de Crohn del Intestino Delgado
{: .text-alpha }

## Resumen en Una Frase

Itopride es un procinético gastrointestinal registrado en Colombia bajo el nombre comercial PRIDOT®.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de Crohn del intestino delgado**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; es una predicción puramente computacional.

<!-- review:begin co-lic-20261105-itopride-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Itopride es un procinético gastrointestinal registrado en Colombia bajo el nombre comercial PRIDOT®, cuyo registro sanitario figura únicamente como cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-itopride-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Itoprida (el registro no detalla una indicación clínica específica) |
| Nueva Indicación Predicha | Enfermedad de Crohn del intestino delgado |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción registrado. Según el conocimiento farmacológico general, itopride es un antagonista del receptor de dopamina D2 y un inhibidor de la acetilcolinesterasa, que estimula la motilidad del tracto digestivo superior.

No se ha establecido un vínculo mecanístico plausible entre este mecanismo y la inflamación transmural de origen inmunológico de la enfermedad de Crohn. El puntaje alto del modelo (0.9990) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; además, no está respaldado por ningún ensayo ni publicación. Además, un procinético podría estar contraindicado en estenosis u obstrucción, complicaciones frecuentes en el Crohn del intestino delgado.

### Otras predicciones del modelo

Todas las predicciones restantes también tienen nivel de evidencia L5, sin ensayos ni literatura, y recomendación Hold:

| Posición | Enfermedad | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Insuficiencia venosa | 0.9923 | Sin conexión farmacológica clara; el puntaje proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. |
| 3 | Aclorhidria | 0.9916 | Vínculo débil: itopride podría aliviar síntomas dispépticos, pero no trata la pérdida de secreción ácida. |
| 4 | Hernia de hiato | 0.9902 | La más plausible biológicamente (posible mejoría del vaciamiento gástrico y del tono del esfínter esofágico inferior), aunque el beneficio sería solo sintomático. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20199458 | PRIDOT® | TABLETA RECUBIERTA | ITOPRIDA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-itopride-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Itopride los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | FARMA DE COLOMBIA S.A.S. | 1 |
| Descripción ATC | ITOPRIDA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-itopride-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura (nivel L5) y carece de un vínculo mecanístico plausible con la enfermedad de Crohn. Además, el uso de un procinético podría ser riesgoso en presencia de estenosis u obstrucción.

<!-- review:begin co-lic-20261105-itopride-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado, y el uso de un procinético podría ser riesgoso en presencia de estenosis u obstrucción." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-itopride-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), indispensable para cualquier evaluación de seguridad
- Complementar los datos del mecanismo de acción desde DrugBank
- Realizar una revisión sistemática de la literatura y de registros de ensayos para cada indicación predicha
- Priorizar, si se continúa el análisis, la hernia de hiato como indicación biológicamente más plausible
- Evaluar la viabilidad regulatoria en Colombia

<!-- review:begin co-lic-20261201s-itopride-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Evaluar la viabilidad regulatoria, dado que no existe un producto vigente en el mercado colombiano" Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-itopride-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyo registro sanitario figura únicamente como cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado, y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „no existe un producto vigente“ → viabilidad regulatoria en Colombia | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

