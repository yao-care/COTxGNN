---
layout: default
title: Mebendazole
parent: Solo Predicción del Modelo (L5)
nav_order: 419
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Mebendazole: nueva indicación predicha, Acné (nivel de evidencia L5). Indicación original: Mebendazol"
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
---

# Mebendazole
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

## Mebendazol: De Antihelmíntico (Mebendazol) a Acné
{: .text-alpha }

## Resumen en Una Frase

Mebendazol es un antihelmíntico del grupo de los benzimidazoles, registrado en Colombia como mebendazol en suspensión oral.
El modelo TxGNN predice que podría ser efectivo para **acné**, pero actualmente no hay **ningún ensayo clínico** y solo existe **1 publicación** (un reporte de caso sobre esparganosis, sin relación directa con el acné) que respalde esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Mebendazol (el registro no detalla la indicación; se trata de un antiparasitario) |
| Nueva Indicación Predicha | Acné |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mebendazole (traducción no oficial): «El mebendazol, un bencimidazol, es un antihelmíntico. […] El mebendazol interfiere con la formación de tubulina celular en el helminto y causa cambios degenerativos ultraestructurales en su intestino. Como resultado, se alteran su captación de glucosa y sus funciones digestivas y reproductivas, lo que conduce a la inmovilización, la inhibición de la producción de huevos y la muerte del helminto.» Texto original en inglés: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), versión del 2021-10-05; consultado el 2026-11-19). Según la información conocida, mebendazol es un antihelmíntico benzimidazólico que se une a la beta-tubulina del parásito e inhibe la polimerización de los microtúbulos. Su eficacia en infecciones parasitarias intestinales es conocida.

El acné vulgar depende de la producción excesiva de sebo, la hiperqueratinización folicular, la colonización por *Cutibacterium acnes* y la inflamación. No se identificó un vínculo mecanístico creíble con la alteración de los microtúbulos. Un posible efecto antiproliferativo o antiinflamatorio sobre sebocitos o queratinocitos es puramente especulativo.

El puntaje alto de TxGNN (0.9920) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No está respaldado por datos clínicos ni mecanísticos. Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Reporte de caso | The American Journal of Tropical Medicine and Hygiene | Primer caso de esparganosis proliferativa humana en el hemisferio sur (Venezuela). El paciente presentaba lesiones nodulares y papulares similares al acné, junto con anemia, eosinofilia y abscesos. No evalúa mebendazol como tratamiento del acné. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19946472 | CHALVER ZAKOR ®SUSPENSION | SUSPENSION ORAL | MEBENDAZOL | Vigente |
| 19948951 | ASCAZOL® 100 MG/5ML SUSPENSION | SUSPENSION ORAL | MEBENDAZOL | Vigente |
| 29136 | CHALVER ZAKOR® 100 MG TABLETAS | TABLETA | MEBENDAZOL | Temp. no comerc - Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-mebendazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mebendazole los datos contienen 3 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION ORAL | 2 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S | 1 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 1 |
| Descripción ATC | MEBENDAZOL | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mebendazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no provienen del prospecto): enfermedad hepática y enfermedad de la vesícula biliar.
- **Interacciones Farmacológicas**: se identificaron 10 interacciones, la mayoría de nivel moderado:
  - Moderadas: metronidazol, yoduro I-131, yoduro I-123, fenobarbital, carbamazepina, ritonavir, fosfenitoína, fenitoína y primidona.
  - Leve: cimetidina.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos y sin vínculo mecanístico plausible con el acné.

<!-- review:begin co-lic-20261105-mebendazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos y sin vínculo mecanístico plausible con el acné. Además, los dos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mebendazole-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA para completar la revisión de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar estudios preclínicos (por ejemplo, en sebocitos o queratinocitos) que respalden alguna hipótesis mecanística.
- Evaluar la compatibilidad de la vía de administración (la presentación existente es oral, y el acné suele tratarse de forma tópica o sistémica con otros fármacos).
- Reconsiderar la candidatura solo si aparece evidencia clínica o mecanística sólida.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

