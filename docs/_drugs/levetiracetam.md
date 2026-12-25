---
layout: default
title: Levetiracetam
parent: Solo Predicción del Modelo (L5)
nav_order: 395
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "LEVETIRACETAM"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Levetiracetam: nueva indicación predicha, Beta-ketothiolase deficiency (nivel de evidencia L5). Indicación original: LEVETIRACETAM"
---

# Levetiracetam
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

## Levetiracetam: Beta-ketothiolase deficiency
{: .text-alpha }

## Resumen en Una Frase

Levetiracetam es un fármaco antiepiléptico que modula la proteína de vesículas sinápticas SV2A. En Colombia sus registros sanitarios solo aparecen con el texto "LEVETIRACETAM" como indicación, sin detalle clínico.
Esta predicción coincide con la práctica clínica actual, por lo que podría no ser un reposicionamiento en sentido estricto.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LEVETIRACETAM |
| Nueva Indicación Predicha | Beta-ketothiolase deficiency |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

**Nota sobre la selección de la indicación:** los datos incluyen 10 indicaciones predichas. Este informe se centra en el **estado epiléptico**, la indicación con la evidencia más sólida (L1). Las demás indicaciones se resumen al final.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Levetiracetam (traducción no oficial): «Se desconoce(n) el(los) mecanismo(s) preciso(s) mediante el(los) cual(es) el levetiracetam ejerce su efecto antiepiléptico. Se ha descrito para el levetiracetam un sitio de unión neuronal saturable y estereoselectivo en tejido cerebral de rata. Los datos experimentales indican que este sitio de unión es la proteína de las vesículas sinápticas SV2A, que se cree que participa en la regulación de la exocitosis de las vesículas.» Texto original en inglés: "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), versión del 2026-11-11; consultado el 2026-11-19). Según la literatura recuperada, levetiracetam se une a la proteína de vesículas sinápticas SV2A e inhibe la liberación de neurotransmisores. También se describe una posible inhibición de canales de calcio tipo L.

La indicación original (epilepsia, crisis focales y generalizadas) y el estado epiléptico comparten la misma base fisiopatológica: hiperexcitabilidad neuronal con fallo de los mecanismos de terminación de las crisis. Reducir la liberación sináptica de neurotransmisores es una vía plausible para detener crisis prolongadas.

La predicción está respaldada por ensayos de Fase 3 con diseño robusto. Las guías y revisiones ya incluyen a levetiracetam como opción de segunda línea tras las benzodiacepinas. Por ello, esta predicción refleja más una práctica ya establecida que un hallazgo nuevo.

---

## Evidencia de Ensayos Clínicos

Se listan los 10 ensayos más relevantes de los 16 registrados.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01960075](https://clinicaltrials.gov/study/NCT01960075) | Fase 3 | Completado | 478 | Comparación ciega de fosfenitoína, ácido valproico y levetiracetam en estado epiléptico refractario a benzodiacepinas (ESETT) |
| [NCT01150331](https://clinicaltrials.gov/study/NCT01150331) | Fase 3 | Completado | 203 | Levetiracetam IV + clonazepam vs. clonazepam solo en estado epiléptico tónico-clónico prehospitalario |
| [NCT02920060](https://clinicaltrials.gov/study/NCT02920060) | Fase 2 | Completado | 80 | Levetiracetam vs. valproato en niños con estado epiléptico convulsivo refractario |
| [NCT04926844](https://clinicaltrials.gov/study/NCT04926844) | Fase 2 | Completado | 144 | Levetiracetam + midazolam en estado epiléptico convulsivo generalizado pediátrico |
| [NCT07046611](https://clinicaltrials.gov/study/NCT07046611) | Fase 2/3 | Reclutando | 124 | Ketamina + levetiracetam vs. levetiracetam solo como segunda línea en niños |
| [NCT06907173](https://clinicaltrials.gov/study/NCT06907173) | Fase 3 | Reclutando | 770 | KESETT: ketamina adicional a levetiracetam vs. levetiracetam solo |
| [NCT06403150](https://clinicaltrials.gov/study/NCT06403150) | Fase 4 | Completado | 62 | Levetiracetam vs. fosfenitoína en estado epiléptico convulsivo, abierto |
| [NCT04176887](https://clinicaltrials.gov/study/NCT04176887) | Fase 4 | Desconocido | 60 | Levetiracetam vs. fenitoína en estado epiléptico pediátrico |
| [NCT07052136](https://clinicaltrials.gov/study/NCT07052136) | N/A | Completado | 138 | Levetiracetam vs. ácido valproico en estado epiléptico pediátrico |
| [NCT07098728](https://clinicaltrials.gov/study/NCT07098728) | N/A | Reclutando | 180 | Levetiracetam IV vs. fenobarbital IV en niños con crisis prolongadas refractarias a benzodiacepinas |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31774955](https://pubmed.ncbi.nlm.nih.gov/31774955/) | 2019 | ECA | N Engl J Med | Ensayo aleatorizado de tres anticonvulsivantes en estado epiléptico refractario a benzodiacepinas |
| [32203691](https://pubmed.ncbi.nlm.nih.gov/32203691/) | 2020 | ECA (análisis secundario) | Lancet | ESETT por grupo de edad: eficacia y seguridad de levetiracetam, fosfenitoína y valproato |
| [33190679](https://pubmed.ncbi.nlm.nih.gov/33190679/) | 2020 | ECA | Health Technol Assess | EcLiPSE: levetiracetam como alternativa a fenitoína de segunda línea en niños |
| [35333156](https://pubmed.ncbi.nlm.nih.gov/35333156/) | 2022 | Revisión basada en evidencia | Health Technol Assess | Tratamiento prehospitalario y de urgencias del estado epiléptico convulsivo en adultos |
| [38580318](https://pubmed.ncbi.nlm.nih.gov/38580318/) | 2024 | Revisión | Semin Neurol | Fenitoína, ácido valproico y levetiracetam se recomiendan en la fase urgente, con perfiles de seguridad y eficacia similares |
| [38830068](https://pubmed.ncbi.nlm.nih.gov/38830068/) | 2024 | Revisión | Continuum | Panorama del manejo emergente del estado epiléptico |
| [38117319](https://pubmed.ncbi.nlm.nih.gov/38117319/) | 2024 | Revisión | Intensive Care Med | Estado epiléptico en UCI: diagnóstico y manejo |
| [37391637](https://pubmed.ncbi.nlm.nih.gov/37391637/) | 2023 | Revisión | Pediatr Rev | Benzodiacepinas, levetiracetam, fosfenitoína y valproato pueden detener el estado epiléptico |
| [34659919](https://pubmed.ncbi.nlm.nih.gov/34659919/) | 2021 | Revisión | Cureus | Comparación entre fenitoína y levetiracetam en estado epiléptico |
| [39626562](https://pubmed.ncbi.nlm.nih.gov/39626562/) | 2025 | Guía | Brain Dev | Guías japonesas 2023 para el estado epiléptico pediátrico |

---

<!-- review:begin co-lt-20261225-levetiracetam-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Levetiracetam como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00537238](https://clinicaltrials.gov/study/NCT00537238) | Pregabalin Versus Levetiracetam In Partial Seizures | Phase 3 | Completed | 509 | Pfizer Investigational Site | 2007-10 – 2012-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-levetiracetam-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19936411 | KEPPRA ® TABLETAS 1000 MG | TABLETA RECUBIERTA | LEVETIRACETAM | Vigente |
| 19936412 | KEPPRA ® TABLETAS 500 MG | TABLETA RECUBIERTA | LEVETIRACETAM | Vigente |
| 19975838 | KEPPRA® SOLUCION ORAL | SOLUCION ORAL | LEVETIRACETAM | Vigente |
| 19999765 | KEPPRA ® CONCENTRADO PARA SOLUCION PARA PERFUSION 100MG/ ML | SOLUCION INYECTABLE | LEVETIRACETAM | Vigente |
| 20007895 | CEUMID® COMPRIMIDOS RECUBIERTOS 1000 MG | TABLETA CUBIERTA CON PELICULA | LEVETIRACETAM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-levetiracetam-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Levetiracetam los datos contienen 20 registro(s): 15 vigente(s) y 2 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 9 |
| Forma farmacéutica | SOLUCION ORAL | 4 |
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | GLAXOSMITHKLINE TRADING SERVICES LIMITED. | 4 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 2 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | GENFAR S.A | 1 |
| Titular del registro | GALENICUM HEALTH COLOMBIA SAS | 1 |
| Titular del registro | ALTADIS FARMACÉUTICA S.A | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | LEVETIRACETAM | 15 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-levetiracetam-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no provienen del prospecto):** trastornos de ansiedad, trastornos neuróticos, trastorno distímico, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, trastornos psicóticos y esquizofreniformes, trastorno esquizoafectivo, trastorno mental, neutropenia, agranulocitosis, leucopenia, pancitopenia y trastorno de despersonalización. Deben verificarse contra la ficha técnica.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Las de nivel moderado incluyen morfina (incluida la liposomal), dronabinol, metoclopramida, nabilona, opio y sibutramina. Otras tienen nivel desconocido, por ejemplo calcitriol, pantoprazol, glimepirida, mesalazina, doxiciclina, clotrimazol, metformina, omeprazol, lansoprazol, vancomicina, atropina, levocarnitina y triamcinolona.
- **Señales de seguridad en la literatura:** reportes de hiponatremia, hiperplasia gingival, agravamiento de crisis (hasta 18% en ciertas poblaciones) e irritabilidad o efectos conductuales.

<!-- review:begin co-lic-20261105-levetiracetam-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros sanitarios están **cancelados**; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-levetiracetam-1 -->

No se dispone del prospecto de INVIMA, por lo que las advertencias y contraindicaciones oficiales deben consultarse en el prospecto.

---

## Otras Indicaciones Predichas (Resumen)

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Dos ensayos de Fase 3 completados (NCT01960075 con 478 pacientes y NCT01150331 con 203) y un ECA publicado en NEJM respaldan el uso de levetiracetam en estado epiléptico, lo que corresponde al nivel L1. Sin embargo, esto ya forma parte de la práctica clínica.

<!-- review:begin co-lic-20261105-levetiracetam-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, esto ya forma parte de la práctica clínica, y en Colombia no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-levetiracetam-2 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA para completar advertencias y contraindicaciones (brecha de datos bloqueante para la evaluación de seguridad).
- Complementar los datos del mecanismo de acción desde DrugBank.
- Definir dosificación por edad y un plan de monitoreo de efectos adversos conductuales, función renal, hiponatremia y parámetros hematológicos, dadas las señales de seguridad del grafo y la literatura.
- Revisar la vía de administración: el estado epiléptico requiere formulación intravenosa.

<!-- review:begin co-lic-20261105-levetiracetam-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria: los cuatro registros están cancelados, por lo que debe verificarse si existe algún producto vigente o si se requiere una nueva solicitud ante INVIMA. / Obtener el prospecto de INVIMA para completar advertencias y contraindicaciones (brecha de datos bloqueante para la evaluación de seguridad)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-levetiracetam-3 -->

<!-- review:begin co-lic-20261105-levetiracetam-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Revisar la vía de administración: el estado epiléptico requiere formulación intravenosa, y el único registro inyectable (Keppra, concentrado para perfusión) está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-levetiracetam-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros sanitarios están **cancelados**; no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y en Colombia no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Confirmar la situación regulatoria: los cuatro registros están cancelados, por lo que debe verificarse si existe algún producto vigente o si" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el único registro inyectable (Keppra, concentrado para perfusión) está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

