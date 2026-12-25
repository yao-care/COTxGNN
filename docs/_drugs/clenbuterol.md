---
layout: default
title: Clenbuterol
parent: Solo Predicción del Modelo (L5)
nav_order: 164
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Clenbuterol: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: Combinaciones"
monitor_inn: "clenbuterol"
drugbank_id: DB01407
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Clenbuterol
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

## Clenbuterol: De Combinaciones (Indicación No Especificada) a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Clenbuterol figura en registros sanitarios colombianos únicamente como componente de jarabes combinados, cuya indicación aprobada aparece solo como "COMBINACIONES". El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Combinaciones (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9919 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, clenbuterol es un agonista adrenérgico beta-2, y su uso en Colombia se limitó a jarabes combinados (como Mucosolvan Compositum y Broncochem F), de tipo respiratorio. Esa clasificación se infiere de los nombres de los productos, no de una indicación registrada.

Mecanísticamente, la señalización beta-adrenérgica podría relacionarse con el tono vascular y la regulación neurovascular en la migraña. Sin embargo, esta relación es especulativa: la profilaxis de la migraña se hace con betabloqueadores, que son antagonistas, por lo que la dirección del efecto de un agonista es incierta y podría ser contraria a la terapéutica.

La segunda predicción, **migraña con aura del tronco encefálico** (puntaje 0.9904), probablemente está impulsada por su cercanía ontológica con el término "trastorno de migraña" y no por evidencia independiente. Ambas predicciones no deben considerarse señales independientes.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980176 | MUCOSOLVAN COMPOSITUM JARABE ADULTOS | JARABE | COMBINACIONES | Vigente |
| 20006386 | BRONSINEX JARABE | JARABE | CLENBUTEROL | Vigente |
| 204457 | BRONCOCHEM® F JARABE ADULTOS | SOLUCION ORAL | COMBINACIONES | Vigente |
| 204458 | BRONCOCHEM F JARABE NIÑOS | JARABE | COMBINACIONES | Vigente |
| 26875 | MUCOSOLVAN COMPOSITUM JARABE PEDIATRICO. 7.5 MG / 0.005MG / 5ML. | JARABE | COMBINACIONES | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-clenbuterol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Clenbuterol los datos contienen 7 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | JARABE | 4 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Titular del registro | OPELLA HEALTHCARE COLOMBIA SAS | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICAS.A. | 1 |
| Titular del registro | LABORATORIOS SIGFRIED S.A.S. | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | OPELLA HEALTHCARE COLOMBIA S.A.S | 1 |
| Descripción ATC | COMBINACIONES | 4 |
| Descripción ATC | CLENBUTEROL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-clenbuterol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos ni publicaciones. Además, el mecanismo beta-agonista va en sentido opuesto al de los tratamientos profilácticos establecidos (betabloqueadores).

<!-- review:begin co-lic-20261105-clenbuterol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el mecanismo beta-agonista va en sentido opuesto al de los tratamientos profilácticos establecidos (betabloqueadores), y no hay productos vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-clenbuterol-1 -->

**Para avanzar se necesita:**
- Obtener el mecanismo de acción desde DrugBank y analizar el vínculo mecanístico con la migraña, incluida la dirección del efecto.
- Descargar y analizar el prospecto de INVIMA para completar advertencias y contraindicaciones, un paso necesario antes del tamizaje de seguridad.
- Buscar evidencia preclínica o clínica sobre agonistas beta-2 en migraña.
- Tratar la migraña con aura del tronco encefálico como parte de la misma señal, no como evidencia adicional.

<!-- review:begin co-lic-20261105-clenbuterol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la indicación real de los productos combinados cancelados y evaluar la compatibilidad de vías de administración. / Tratar la migraña con aura del tronco encefálico como parte de la misma señal, no como evidencia adicional." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-clenbuterol-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y no hay productos vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la indicación real de los productos combinados cancelados y evaluar la compatibilidad de vías de administración" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

