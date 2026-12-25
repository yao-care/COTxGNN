---
layout: default
title: Diosmin
parent: Solo Predicción del Modelo (L5)
nav_order: 224
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Diosmin: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: DIOSMIN COMBINACIONES"
monitor_inn: "diosmin"
predicted_indications: ["amenorrhea (disease)"]
---

# Diosmin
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

## Diosmina: De Combinaciones de Diosmina (Insuficiencia Venosa) a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Diosmina es un flavonoide venoactivo, registrado en Colombia con la indicación "Diosmin combinaciones" (producto VEDIPAL®), y utilizado en general para la insuficiencia venosa crónica y las hemorroides.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DIOSMIN COMBINACIONES |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Diosmin es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la diosmina es un flavonoide venoactivo que se usa en insuficiencia venosa crónica y hemorroides, con efectos propuestos sobre el tono venoso, la permeabilidad capilar y la inflamación.

No se identifica un vínculo mecanístico establecido con la amenorrea. Las causas de esta última suelen ser hormonales o estructurales (disfunción del eje hipotálamo-hipófisis-ovario, síndrome de ovario poliquístico, hiperprolactinemia, anomalías uterinas o del tracto de salida), y ninguno de los efectos propuestos de la diosmina se ha relacionado con ellas.

El único respaldo de esta indicación es el puntaje alto de TxGNN (0.9942), que es una predicción computacional y no evidencia clínica. Por ello, la predicción debe considerarse una hipótesis sin sustento mecanístico por ahora.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19962154 | DIOSMINA500MG | TABLETA CUBIERTA CON PELICULA | DIOSMIN | Vigente |
| 20004470 | VEDIPAL® COMPRIMIDOS RECUBIERTOS | TABLETA RECUBIERTA | DIOSMIN COMBINACIONES | Vigente |
| 20114716 | VEDIPAL ® 1000 | TABLETA RECUBIERTA | DIOSMIN COMBINACIONES | Vigente |
| 20193546 | PERIVASC® 500 TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | DIOSMIN | Vigente |
| 20193851 | PERIVASC® 1000MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | DIOSMIN | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-diosmin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Diosmin los datos contienen 7 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 4 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | MONTE VERDE S.A. | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Descripción ATC | DIOSMIN | 3 |
| Descripción ATC | DIOSMIN COMBINACIONES | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-diosmin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo (nivel de evidencia L5), sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible con la amenorrea.

<!-- review:begin co-lic-20261105-diosmin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el puntaje del modelo (nivel de evidencia L5), sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible con la amenorrea. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-diosmin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la diosmina (por ejemplo, desde DrugBank) para evaluar un posible vínculo con la amenorrea
- Revisión de la literatura preclínica y clínica sobre diosmina y trastornos menstruales o del eje hormonal
- Prospecto del INVIMA con advertencias y contraindicaciones para completar el análisis de seguridad
- Evaluación de la viabilidad regulatoria
- Confirmar la compatibilidad de vías de administración y la similitud con la indicación original, hoy pendientes

<!-- review:begin co-lic-20261105-diosmin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluación de la viabilidad regulatoria, dado que no hay registros vigentes en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-diosmin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

