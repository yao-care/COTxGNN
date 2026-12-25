---
layout: default
title: Primidone
parent: Solo Predicción del Modelo (L5)
nav_order: 535
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Primidone: nueva indicación predicha, Neoplasia del nervio trigémino (nivel de evidencia L5). Indicación original: PRIMIDONA"
monitor_inn: "primidone"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Primidone
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Primidona: De Indicación No Especificada a Neoplasia del Nervio Trigémino
{: .text-alpha }

## Resumen en Una Frase

Primidona es un anticonvulsivo cuyo registro sanitario en Colombia (tabletas de 250 mg) figura solo con el nombre del principio activo, sin una indicación detallada.
El modelo TxGNN predice como primera opción **neoplasia del nervio trigémino** (puntaje 0.9999), pero **sin ensayos clínicos ni publicaciones** que la respalden; es una predicción puramente computacional y mecanísticamente poco plausible.
Entre las demás predicciones, la **neuralgia del trigémino** es la más verosímil clínicamente, aunque con evidencia solo indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PRIMIDONA (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Neoplasia del nervio trigémino |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Primidone (traducción no oficial): «MYSOLINE eleva los umbrales convulsivos por electrochoque o por choque químico, o altera los patrones de las convulsiones, en animales de experimentación. Se desconoce el mecanismo o los mecanismos de la acción antiepiléptica de la primidona. La primidona per se tiene actividad anticonvulsiva, al igual que sus dos metabolitos, el fenobarbital y la feniletilmalonamida (PEMA).» Texto original en inglés: "MYSOLINE raises electro- or chemoshock seizure thresholds or alters seizure patterns in experimental animals. The mechanism(s) of primidone’s antiepileptic action is not known. Primidone per se has anticonvulsant activity as do its two metabolites, phenobarbital and phenylethylmalonamide (PEMA)." ([DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46), versión del 2026-09-10; consultado el 2026-11-19). Según la información conocida, la primidona es un antiepiléptico que se metaboliza a fenobarbital y feniletilmalonamida (PEMA). El fenobarbital potencia la inhibición mediada por el receptor GABA-A, y la primidona también modula canales de sodio. Su eficacia en epilepsia está bien establecida.

Para la neoplasia del nervio trigémino **no existe un vínculo mecanístico plausible**: no hay un mecanismo antineoplásico conocido para la primidona. El puntaje (0.9999) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como la neuralgia del trigémino, y no evidencia biológica. Este puntaje tan alto debe interpretarse con cautela.

Otras predicciones del modelo sí guardan relación con la acción antiepiléptica: epilepsias reflejas (convulsiones por pensamiento, sobresalto, alimentación, micción, estímulos sonoros, lectura u orgasmo) y neuralgia del trigémino. Ahí el mecanismo es plausible, pero la evidencia es indirecta (ver más abajo). La deficiencia de beta-cetotiolasa, en cambio, es un trastorno metabólico sin conexión conocida con la primidona.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para ninguna de las indicaciones predichas.

---

## Evidencia de Literatura

Para la indicación principal (neoplasia del nervio trigémino) actualmente no hay literatura relacionada disponible. A modo de referencia, estas son las publicaciones asociadas a la predicción más plausible clínicamente, **neuralgia del trigémino** (puesto 9 del modelo):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15246950](https://pubmed.ncbi.nlm.nih.gov/15246950/) | 2004 | Revisión | Epileptic Disorders | Uso de antiepilépticos en indicaciones distintas de la epilepsia; la evidencia proviene sobre todo de series de casos y estudios pequeños |
| [3092407](https://pubmed.ncbi.nlm.nih.gov/3092407/) | 1986 | Revisión | Ther Drug Monit | Interacciones de la carbamazepina, incluido su efecto sobre primidona y fenobarbital |
| [8877250](https://pubmed.ncbi.nlm.nih.gov/8877250/) | 1996 | Revisión | Clin Pharmacokinet | Interacciones farmacocinéticas de la carbamazepina, usada también en neuralgia del trigémino |
| [26018946](https://pubmed.ncbi.nlm.nih.gov/26018946/) | 2015 | Revisión | Clin Biochem | Monitoreo del metabolito activo de la carbamazepina |
| [13480440](https://pubmed.ncbi.nlm.nih.gov/13480440/) | 1957 | Revisión | Gazette médicale de France | Tratamiento médico de la neuralgia esencial del trigémino con diversos antiepilépticos |
| [41806836](https://pubmed.ncbi.nlm.nih.gov/41806836/) | 2026 | Estudio animal | Cell Rep Med | Papel de TRPM3 en dolor neuropático orofacial en ratón |

La literatura es mayoritariamente sobre carbamazepina; **no se encontró ningún estudio clínico específico de primidona** en neuralgia del trigémino.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20132767 | PRIMIDONA 250 MG TABLETAS | TABLETA | PRIMIDONA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

El producto estaba a cargo del Fondo Nacional de Estupefacientes (Ministerio de Salud y Protección Social).

<!-- review:begin co-lic-20261105-primidone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El producto estaba a cargo del Fondo Nacional de Estupefacientes (Ministerio de Salud y Protección Social). No hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-primidone-1 -->

---

<!-- review:begin co-lf-20261225-primidone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Primidone los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | FONDO NACIONAL DE ESTUPEFACIENTES- MINISTERIO DE SALUD Y PROTECCION SOCIAL | 1 |
| Descripción ATC | PRIMIDONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-primidone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no del prospecto):** porfirias (incluida la porfiria hereditaria), enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trastornos hematológicos (trombocitopenia, neutropenia, agranulocitosis, leucopenia, pancitopenia, anemias), abuso o dependencia de sustancias, apnea del sueño y síndromes de hipoventilación central, y trastornos de ansiedad, neuróticos o distímicos.
- **Interacciones farmacológicas:** se identificaron 273 interacciones. Entre las principales:
  - **Mayores:** morfina y eliglustat.
  - **Moderadas:** doxiciclina, hidrocortisona, dexametasona, betametasona, triamcinolona, colecalciferol, calcifediol, calcitriol, pioglitazona, bupropión, aprepitant, metronidazol, canagliflozina, saxagliptina, difenoxina, difenoxilato y dronabinol.
  - **Menores:** cimetidina.

La información de advertencias del prospecto de INVIMA no estaba disponible; consultar el prospecto para confirmar la seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación principal (neoplasia del nervio trigémino) carece de ensayos, literatura y plausibilidad mecanística, por lo que su puntaje alto es solo un artefacto del modelo. El perfil de seguridad es exigente (contraindicaciones hematológicas, hepáticas y renales, y numerosas interacciones).

<!-- review:begin co-lic-20261105-primidone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario en Colombia está cancelado y el perfil de seguridad es exigente (contraindicaciones hematológicas, hepáticas y renales, y numerosas interacciones)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-primidone-2 -->

**Para avanzar se necesita:**
- Replantear la prioridad: la **neuralgia del trigémino** (nivel L4, etapa S1, "pregunta de investigación") es la candidata más razonable, aunque la carbamazepina y la oxcarbazepina ya tienen eficacia establecida, lo que limita la necesidad no cubierta.
- Revisión sistemática de primidona en neuralgia del trigémino y epilepsias reflejas, ya que la evidencia actual es indirecta (reportes de caso, revisiones generales y modelos animales).
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones, y los datos del mecanismo de acción desde DrugBank.
- Plan de monitoreo de seguridad (hemograma, función hepática y renal, interacciones) antes de cualquier estudio.

<!-- review:begin co-lic-20261105-primidone-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria: no hay registros vigentes en Colombia, por lo que cualquier uso requeriría un nuevo registro o importación. / Plan de monitoreo de seguridad (hemograma, función hepática y renal, interacciones) antes de cualquier estudio." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-primidone-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "No hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria: no hay registros vigentes en Colombia, por lo que cualquier uso requeriría un nuevo registro o importación" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

