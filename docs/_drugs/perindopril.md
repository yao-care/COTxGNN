---
layout: default
title: Perindopril
parent: Solo Predicción del Modelo (L5)
nav_order: 509
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Perindopril: nueva indicación predicha, enfermedad renal hipertensiva maligna (nivel de evidencia L5). Indicación original: Perindopril y amlodipino"
monitor_inn: "PERINDOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Perindopril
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

## Perindopril: De Perindopril y Amlodipino a enfermedad renal hipertensiva maligna
{: .text-alpha }

## Resumen en Una Frase

Perindopril es un inhibidor de la enzima convertidora de angiotensina (IECA), registrado en Colombia en una combinación con amlodipino (Coveram®) para el tratamiento de la hipertensión.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal hipertensiva maligna**, pero actualmente hay **0 ensayos clínicos** y solo **1 publicación** con relevancia muy limitada, por lo que la predicción carece de respaldo real.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Perindopril y amlodipino |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna |
| Puntaje de Predicción TxGNN | 0.9977 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Perindopril (traducción no oficial): «El perindopril erbumina es un profármaco del perindoprilat, que inhibe la ECA en seres humanos y en animales. Se cree que el mecanismo por el cual el perindoprilat reduce la presión arterial es principalmente la inhibición de la actividad de la ECA.» Texto original en inglés: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), versión del 2024-03-13; consultado el 2026-12-01). Según la información conocida, perindopril pertenece a la clase de los IECA, que reducen la presión arterial y la presión intraglomerular mediante el bloqueo del sistema renina-angiotensina-aldosterona (SRAA). Su eficacia en hipertensión está establecida, y mecanísticamente podría ser aplicable a la lesión renal de origen hipertensivo.

La relación entre la indicación original (hipertensión, en combinación con amlodipino) y la nueva indicación (daño renal por hipertensión maligna) es biológicamente plausible: ambas comparten la sobreactivación del SRAA y el daño vascular renal por presión elevada.

Sin embargo, el puntaje alto del modelo se apoya solo en un razonamiento general de clase. La única publicación recuperada trata sobre la función del riñón solitario tras nefrectomía por cáncer renal, no sobre nefropatía hipertensiva maligna ni sobre perindopril. Además, en hipertensión grave con posible estenosis de la arteria renal, los IECA conllevan riesgo de lesión renal aguda.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | Cohorte | Urologiia (Moscú) | Estado funcional del riñón solitario tras nefrectomía por cáncer renal; no aborda perindopril ni nefropatía hipertensiva maligna |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20004571 | BI PRETERAX ® 5.0 MG | TABLETA CUBIERTA CON PELICULA | PERINDOPRIL Y DIURETICOS | Vigente |
| 20007272 | COVERAM ® 5 MG / 5 MG COMPRIMIDOS | TABLETA | PERINDOPRIL Y AMLODIPINO | Vigente |
| 20007274 | COVERAM® 10 MG / 5MG COMPRIMIDOS | TABLETA | PERINDOPRIL Y AMLODIPINO | Vigente |
| 20007275 | COVERAM® 10 MG /10MG COMPRIMIDOS | TABLETA | PERINDOPRIL Y AMLODIPINO | Vigente |
| 20082410 | COVERATRIX 5 MG/1.25 MG/10 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA | TABLETA CUBIERTA CON PELICULA | PERINDOPRILO. AMLODIPINO E INDAPAMIDA | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-perindopril-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Perindopril los datos contienen 8 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 4 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Titular del registro | LES LABORATOIRES SERVIER | 5 |
| Titular del registro | LES LABORATORIES SERVIER | 2 |
| Titular del registro | LES LABORATORIES SERVIER INDUSTRIE | 1 |
| Descripción ATC | PERINDOPRIL Y AMLODIPINO | 4 |
| Descripción ATC | PERINDOPRIL Y DIURETICOS | 2 |
| Descripción ATC | PERINDOPRILO. AMLODIPINO E INDAPAMIDA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 8 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-perindopril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto):** enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, angioedema (incluido el hereditario, el adquirido y el inducido por bloqueadores del SRAA), neutropenia, agranulocitosis, trastornos hipotensivos, enfermedades del tejido conectivo, enfermedades óseas y del cartílago, y obstrucción de la arteria renal.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Entre las listadas, las de nivel **mayor** son con **citrato de potasio** y **bicarbonato de potasio** (riesgo de hiperpotasemia). Las de nivel moderado incluyen corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.
- **Alerta específica para esta indicación:** en hipertensión grave o maligna con posible estenosis de la arteria renal, los IECA pueden precipitar insuficiencia renal aguda. Esto coincide con la contraindicación por obstrucción de la arteria renal indicada arriba.
- **Reacción adversa documentada en la literatura:** angioedema inducido por IECA, con reportes de casos asociados a perindopril.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es muy alto (0.9977), pero no existen ensayos clínicos y la única publicación recuperada no es pertinente al fármaco ni a la enfermedad. Además, el perfil de seguridad en daño renal y estenosis de la arteria renal es una preocupación importante.

<!-- review:begin co-lic-20261105-perindopril-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el perfil de seguridad en daño renal y estenosis de la arteria renal es una preocupación importante, y no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-perindopril-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank.
- Advertencias y contraindicaciones del prospecto de INVIMA, que no están disponibles y bloquean el tamizaje de seguridad.
- Búsqueda dirigida de literatura clínica sobre IECA en nefropatía hipertensiva maligna.
- Evaluación del riesgo de lesión renal aguda en pacientes con estenosis de la arteria renal.
- Confirmar la situación regulatoria del producto.

<!-- review:begin co-lic-20261105-perindopril-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria del producto, dado que el único registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-perindopril-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

