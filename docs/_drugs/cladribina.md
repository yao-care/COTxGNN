---
layout: default
title: Cladribina
parent: Solo Predicción del Modelo (L5)
nav_order: 195
evidence_level: L5
indication_count: 7
drugbank_id: DB00242
monitor_inn: "Cladribine"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "liver sarcoma"]
last_modified_at: 2026-12-22
description: "Cladribina: nueva indicación predicha, rabdomiosarcoma embrionario parameníngeo (parameningeal embryonal rhabdomyosarcoma) (nivel de evidencia L5). Indicación original: CLADRIBINA"
---

# Cladribina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Cladribina: rabdomiosarcoma embrionario parameníngeo (parameningeal embryonal rhabdomyosarcoma)
{: .text-alpha }

## Resumen en Una Frase

Cladribina es un análogo de nucleósido de purina, resistente a la adenosina desaminasa, que causa roturas del ADN y apoptosis principalmente en linfocitos y monocitos.
El modelo TxGNN predice que podría ser efectivo para **rabdomiosarcoma embrionario parameníngeo (parameningeal embryonal rhabdomyosarcoma)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CLADRIBINA |
| Nueva Indicación Predicha | rabdomiosarcoma embrionario parameníngeo (parameningeal embryonal rhabdomyosarcoma) |
| Puntaje de Predicción TxGNN | 0.9977 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información conocida, cladribina es un análogo de nucleósido de purina resistente a la adenosina desaminasa. Su acción citotóxica se concentra en linfocitos y monocitos con alta actividad de desoxicitidina cinasa, donde provoca roturas de cadena del ADN y apoptosis.

No existen datos mecanísticos que vinculen esta acción con el rabdomiosarcoma embrionario, un tumor sólido de origen mesenquimal. La única justificación plausible es la citotoxicidad genérica de los análogos de nucleósidos, que no es específica de este subtipo y no está respaldada por ningún dato aportado. El vínculo, por tanto, no puede verificarse con la información disponible.

Conviene señalar que el modelo también arroja puntajes altos (entre 0.9970 y 0.9977) para otras entidades del grupo de los rabdomiosarcomas. Probablemente provienen de una misma señal del modelo sobre ese grupo de enfermedades, por lo que no deben interpretarse como corroboraciones independientes.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20036307 | LITAK® | SOLUCION INYECTABLE | CLADRIBINA | Vigente |
| 20141389 | MAVENCLAD® | TABLETA | CLADRIBINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (análogo de nucleósido de purina) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto; seguir las regulaciones de manejo de fármacos citotóxicos |

<!-- review:begin co-lf-20261225-cladribina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cladribina los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | LIPOMED AG | 1 |
| Titular del registro | MERCK S.A. | 1 |
| Descripción ATC | CLADRIBINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cladribina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo, sin ensayos clínicos ni publicaciones que estudien directamente esta enfermedad, por lo que el nivel de evidencia es L5. Además, no hay datos de seguridad ni de mecanismo de acción que permitan evaluar el vínculo.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto aprobado por INVIMA (advertencias y contraindicaciones), indispensable para el tamizaje de seguridad
- Completar los datos del mecanismo de acción desde fuentes como DrugBank
- Estudios preclínicos que evalúen la actividad de cladribina en modelos de rabdomiosarcoma embrionario
- Revisar la literatura para confirmar si existe algún estudio dirigido a esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

