---
layout: default
title: Levothyroxine
parent: Solo Predicción del Modelo (L5)
nav_order: 402
evidence_level: L5
indication_count: 4
monitor_inn: "levothyroxine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Potter sequence", "Carney complex"]
last_modified_at: 2026-11-24
description: "Levothyroxine: nueva indicación predicha, Hipodisplasia/aplasia renal (nivel de evidencia L5). Indicación original: Levotiroxina de sodio"
---

# Levothyroxine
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

## Levotiroxina: De Levotiroxina de sodio (indicación registrada) a Hipodisplasia/aplasia renal
{: .text-alpha }

## Resumen en Una Frase

Levotiroxina (levotiroxina de sodio) es una hormona tiroidea sintética que cuenta en Colombia con registros sanitarios vigentes de INVIMA, cuyo texto de indicación solo indica el nombre del principio activo.
El modelo TxGNN predice que podría ser efectiva para **hipodisplasia/aplasia renal**, pero **no existen ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección; se trata únicamente de una predicción del modelo.

<!-- review:begin co-lic-20261112-levothyroxine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "un registro sanitario vigente" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-levothyroxine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Levotiroxina de sodio (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Hipodisplasia/aplasia renal |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Levothyroxine (traducción no oficial): «Las hormonas tiroideas ejercen sus acciones fisiológicas mediante el control de la transcripción del DNA y de la síntesis de proteínas. La triyodotironina (T3) y la L-tiroxina (T4) difunden al núcleo celular y se unen a proteínas receptoras tiroideas unidas al DNA.» Texto original en inglés: "Thyroid hormones exert their physiologic actions through control of DNA transcription and protein synthesis. Triiodothyronine (T3) and L-thyroxine (T4) diffuse into the cell nucleus and bind to thyroid receptor proteins attached to DNA." ([DailyMed: Levoxyl (levothyroxine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=758588c3-c63e-491b-0aa2-4f50d80cb174), versión del 2026-11-06; consultado el 2026-11-19). Según la información conocida, la levotiroxina es un reemplazo de la hormona tiroidea, y la hormona tiroidea participa en el desarrollo y la función normal del riñón.

Sin embargo, no se establece un vínculo mecanístico directo. La hipodisplasia/aplasia renal es una malformación estructural congénita, generalmente causada por variantes genéticas (por ejemplo, PAX2, HNF1B, RET) que alteran la nefrogénesis. La levotiroxina administrada después del nacimiento no cabría esperar que restaure tejido renal ausente o displásico.

El puntaje alto (0.9967) es solo una predicción del modelo TxGNN (aprendizaje profundo), sin respaldo de ensayos ni literatura. Otras predicciones del mismo modelo (aplasia renal bilateral, secuencia de Potter) pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un blanco terapéutico tratable. La cuarta predicción, el complejo de Carney, tiene solo un vínculo indirecto débil con el eje tiroideo y tampoco cuenta con evidencia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lt-20261225-levothyroxine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Levothyroxine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03634371](https://clinicaltrials.gov/study/NCT03634371) | Bioequivalence Study of Levothyroxine Sodium Tablets 150 mcg | Phase 4 | Unknown | 80 | Universidad de la Sabana | 2018-08-10 – 2018-10-06 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-levothyroxine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19930427 | SYNTHROID® 25 MCG | TABLETA | LEVOTIROXINA DE SODIO | Vigente |
| 19930428 | SYNTHROID® 50 MCG | TABLETA | LEVOTIROXINA DE SODIO | Vigente |
| 19930429 | SYNTHROID® 75 MCG TABLETAS | TABLETA | LEVOTIROXINA DE SODIO | Vigente |
| 19930430 | SYNTHROID® 88 MCG | TABLETA | LEVOTIROXINA DE SODIO | Vigente |
| 19930431 | SYNTHROID® 100 MCG TABLETAS | TABLETA | LEVOTIROXINA DE SODIO | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-levothyroxine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista proviene de un recuento parcial; pueden existir más registros." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-levothyroxine-1 -->

<!-- review:begin co-lf-20261225-levothyroxine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Levothyroxine los datos contienen 20 registro(s): 20 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 20 |
| Titular del registro | MERCK S.A. | 6 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO LAFRANCOL S.A.S. | 5 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 3 |
| Titular del registro | PROCAPS S.A. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | LABORATORIOS FRANCO COLOMBIANO LAFRANCOL S.A.S | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | LEVOTIROXINA DE SODIO | 20 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 20 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-levothyroxine-1 -->

## Consideraciones de Seguridad

- **Relaciones de contraindicación registradas en el grafo de conocimiento** (no provienen del texto del prospecto): hipertensión y trastornos hipertensivos; hipopituitarismo y deficiencias hormonales hipofisarias (incluido el síndrome de Sheehan); hipogonadismo hipogonadotrópico y síndrome de Kallmann; deficiencia aislada de hormona de crecimiento; osteoporosis y osteoporosis posmenopáusica; diabetes mellitus y cetoacidosis diabética; enfermedad coronaria e infarto de miocardio; enfermedad del timo.
- **Interacciones farmacológicas**: se identificaron 666 interacciones. Entre las listadas, la mayoría son de nivel moderado:
  - Antidiabéticos: acarbosa, metformina, pioglitazona, alogliptina, albiglutida, dulaglutida, canagliflozina, dapagliflozina, empagliflozina, clorpropamida.
  - Inhibidores de la bomba de protones: omeprazol, rabeprazol, dexlansoprazol.
  - Sales de calcio y magnesio: fosfato de calcio, acetato de calcio, óxido de magnesio.
  - Otros: epinefrina, isometepteno, dietilpropión.
  - Cimetidina: interacción de nivel menor.

Consultar el prospecto para las advertencias y contraindicaciones oficiales, que no se pudieron obtener para este informe.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene ensayos clínicos ni publicaciones que la respalden (nivel L5), y la biología de una malformación renal congénita estructural no sugiere que la levotiroxina pueda corregirla. El puntaje alto del modelo no sustituye la evidencia real.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones).
- Obtener datos del mecanismo de acción desde DrugBank.
- Revisión sistemática de literatura que evalúe un posible papel de la hormona tiroidea en el desarrollo renal y en estas malformaciones.
- Evidencia preclínica o clínica que sustente un beneficio en la indicación predicha antes de reconsiderar la decisión.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Levoxyl (levothyroxine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=758588c3-c63e-491b-0aa2-4f50d80cb174) |
| 2026-11-24 | Eliminado: "La lista proviene de un recuento parcial; pueden existir más registros." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 20 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

