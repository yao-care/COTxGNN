---
layout: default
title: Carbetocin
parent: Solo Predicción del Modelo (L5)
nav_order: 136
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Carbetocin: nueva indicación predicha, Síndrome similar a la isotretinoína (nivel de evidencia L5). Indicación original: Carbetocina"
monitor_inn: "carbetocin"
predicted_indications: ["isotretinoin-like syndrome", "Goodman syndrome"]
---

# Carbetocin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Carbetocina: De Carbetocina (indicación sin detallar en el registro) a Síndrome similar a la isotretinoína
{: .text-alpha }

## Resumen en Una Frase

Carbetocina es un análogo de acción prolongada de la oxitocina, utilizado para provocar la contracción uterina y prevenir la hemorragia posparto por atonía uterina.
El modelo TxGNN predice que podría ser efectivo para el **síndrome similar a la isotretinoína**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Carbetocina (el registro sanitario solo indica el nombre del principio activo, sin texto de indicación detallado; el uso clínico conocido es la prevención de hemorragia posparto por atonía uterina) |
| Nueva Indicación Predicha | Síndrome similar a la isotretinoína |
| Puntaje de Predicción TxGNN | 0.9915 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Carbetocin es (traducción no oficial): «Agonista del receptor de oxitocina». Texto original en inglés: "Oxytocin receptor agonist" ([ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668), CC BY-SA 3.0; consultado el 2026-11-19). Según la información farmacológica compilada, la carbetocina es un péptido agonista del receptor de oxitocina (OXTR), con efecto uterotónico de acción prolongada. Su uso establecido es la prevención de la hemorragia posparto. También se menciona una formulación intranasal en desarrollo para el síndrome de Prader-Willi, dirigida a reducir el hambre extrema.

El síndrome similar a la isotretinoína (malformaciones por embriopatía por ácido retinoico) es un trastorno del desarrollo sin una vía conocida que involucre al receptor de oxitocina. Los datos compilados **no sustentan ningún vínculo mecanístico** entre ambas condiciones.

El puntaje alto (0.9915) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no está respaldado por evidencia clínica ni bibliográfica. Sin datos de mecanismo de acción original, no es posible verificar el razonamiento mecanístico. La predicción debe considerarse con mucha cautela.

**Otra predicción del modelo:** el síndrome de Goodman (puntaje 0.9906, rango 13383), una malformación congénita craneofacial y de extremidades, tampoco tiene ensayos, literatura ni vínculo con la señalización de oxitocina. También se clasifica como L5 y Hold, y su plausibilidad biológica es baja.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19984250 | DURATOCIN® 100 MCG/ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | CARBETOCINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-carbetocin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Carbetocin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | FERRING GMBH | 1 |
| Descripción ATC | CARBETOCINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-carbetocin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** solo se identificó una entrada farmacológica (no es una interacción medicamentosa clínica): la carbetocina actúa como ligando del receptor de oxitocina (OXTR), su diana principal. No hay datos de interacciones con otros fármacos.

No se dispone de advertencias ni contraindicaciones del prospecto. Consultar el prospecto para más información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo TxGNN (nivel L5), sin ensayos ni literatura, y sin un vínculo mecanístico plausible entre un agonista del receptor de oxitocina y un síndrome malformativo del desarrollo.

<!-- review:begin co-lic-20261105-carbetocin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo TxGNN (nivel L5), sin ensayos ni literatura, y sin un vínculo mecanístico plausible entre un agonista del receptor de oxitocina y un síndrome malformativo del desarrollo. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-carbetocin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción original y análisis de una posible vía biológica hacia la nueva indicación
- Revisión de literatura preclínica que justifique la hipótesis
- Descarga y análisis del prospecto de INVIMA para advertencias y contraindicaciones
- Evaluación de compatibilidad de vía de administración y de la viabilidad de reposicionar un uterotónico en una condición congénita
- Aclarar la situación regulatoria local

<!-- review:begin co-lic-20261105-carbetocin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria local, dado que no hay registros vigentes" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-carbetocin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

