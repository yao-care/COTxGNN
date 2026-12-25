---
layout: default
title: Mebendazol
parent: Solo Predicción del Modelo (L5)
nav_order: 535
evidence_level: L5
indication_count: 1
drugbank_id: DB00643
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
last_modified_at: 2026-12-22
description: "Mebendazol: nueva indicación predicha, Acné (acne (disease)) (nivel de evidencia L5). Indicación original: MEBENDAZOL"
---

# Mebendazol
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

## Mebendazol: Acné (acne (disease))
{: .text-alpha }

## Resumen en Una Frase

Mebendazol es un antiparasitario de administración oral que se comercializa en Colombia en suspensión y en tableta.
El modelo TxGNN predice que podría ser efectivo para **Acné (acne (disease))**.
Hasta ahora no hay **ningún ensayo clínico** y solo **1 publicación**, un reporte de caso que no estudia el acné directamente.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MEBENDAZOL |
| Nueva Indicación Predicha | Acné (acne (disease)) |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mebendazol (traducción no oficial): «El mebendazol, un bencimidazol, es un antihelmíntico. […] El mebendazol interfiere con la formación de tubulina celular en el helminto y causa cambios degenerativos ultraestructurales en su intestino. Como resultado, se alteran su captación de glucosa y sus funciones digestivas y reproductivas, lo que conduce a la inmovilización, la inhibición de la producción de huevos y la muerte del helminto.» Texto original en inglés: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), versión del 2021-10-05; consultado el 2026-12-21). Se sabe que pertenece a la clase de los antihelmínticos bencimidazólicos. Con la información disponible no es posible explicar por qué podría ser aplicable al acné.

Tampoco hay un análisis que relacione la indicación original con el acné. Esa relación mecanística y la similitud con el uso original figuran como pendientes de evaluar. Por eso, la predicción debe leerse como una señal computacional del modelo y no como una hipótesis respaldada por un mecanismo conocido.

El puntaje de 0.9920 es la salida del modelo TxGNN para esta pareja fármaco-enfermedad y no equivale a evidencia clínica. Sin datos de mecanismo, ensayos ni estudios directos, esta predicción sigue siendo exploratoria.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Reporte de caso | The American Journal of Tropical Medicine and Hygiene | Primer caso de esparganosis proliferativa humana en el hemisferio sur (Venezuela). El paciente presentaba lesiones nodulares y papulares "de aspecto acneiforme", ginecomastia, abscesos subcutáneos, anemia, eosinofilia e hipergammaglobulinemia. No evalúa mebendazol como tratamiento del acné. |

Esta única publicación describe lesiones de apariencia similar al acné dentro de una infección parasitaria. No estudia el acné como enfermedad, de modo que no respalda directamente la predicción.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19946472 | CHALVER ZAKOR ®SUSPENSION | SUSPENSION ORAL | MEBENDAZOL | Vigente |
| 19948951 | ASCAZOL® 100 MG/5ML SUSPENSION | SUSPENSION ORAL | MEBENDAZOL | Vigente |
| 29136 | CHALVER ZAKOR® 100 MG TABLETAS | TABLETA | MEBENDAZOL | Temp. no comerc - Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Según los registros sanitarios locales, mebendazol se encuentra **comercializado** en Colombia, con productos de ingrediente único en formas farmacéuticas orales (suspensión oral y tableta). El detalle de los registros sanitarios lo presenta el programa del sitio.

<!-- review:begin co-lf-20261225-mebendazol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mebendazol los datos contienen 3 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION ORAL | 2 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S | 1 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 1 |
| Descripción ATC | MEBENDAZOL | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mebendazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen mebendazol en acné. La única publicación hallada es un reporte de caso sobre otra condición, por lo que el nivel de evidencia es L5. Además, faltan datos de mecanismo de acción y de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto aprobado por INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde una fuente como DrugBank y evaluar si existe un vínculo plausible con la fisiopatología del acné.
- Realizar una búsqueda bibliográfica dirigida a estudios preclínicos o clínicos que evalúen mebendazol (u otros bencimidazoles) en acné.
- Evaluar la compatibilidad de vía de administración, ya que el acné suele tratarse por vía tópica y los productos locales son solo orales.
- Reconsiderar la decisión solo si aparece evidencia directa sobre acné.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

