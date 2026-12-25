---
layout: default
title: Prasugrel
parent: Solo Predicción del Modelo (L5)
nav_order: 527
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Prasugrel: nueva indicación predicha, Hipertensión pulmonar (nivel de evidencia L5). Indicación original: PRASUGREL"
monitor_inn: "prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
---

# Prasugrel
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Prasugrel: De Indicación Original (Prasugrel) a Hipertensión Pulmonar
{: .text-alpha }

## Resumen en Una Frase

Prasugrel es un antiagregante plaquetario de la clase de las tienopiridinas (antagonista del receptor P2Y12) que figura en los datos del INVIMA como EFFIENT® 10 MG; el texto de indicación del registro sanitario solo dice "PRASUGREL", sin detallar la enfermedad.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar**, pero **no hay ensayos clínicos** y solo **2 publicaciones** poco relacionadas, por lo que la evidencia es únicamente computacional.
La predicción con mayor respaldo indirecto entre las 10 candidatas es **migraña** (2 ensayos clínicos de contexto y 2 estudios en tienopiridinas), que se comenta en la conclusión.

<!-- review:begin co-lic-20261201s-prasugrel-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Prasugrel es un antiagregante plaquetario de la clase de las tienopiridinas (antagonista del receptor P2Y12), comercializado en Colombia como EFFIENT® 10 MG; el texto de indicación del registro sanitario solo dice "PRASUGREL", sin detallar la enfermedad." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-prasugrel-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PRASUGREL (el registro no detalla la enfermedad; el uso conocido es la prevención de eventos aterotrombóticos) |
| Nueva Indicación Predicha | Hipertensión pulmonar |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prasugrel (traducción no oficial): «El prasugrel es un inhibidor de la activación y la agregación plaquetarias mediante la unión irreversible de su metabolito activo a la clase P2Y 12 de receptores de ADP en las plaquetas.» Texto original en inglés: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), versión del 2022-09-07; consultado el 2026-11-19). Según la información conocida, prasugrel es una tienopiridina que inhibe el receptor plaquetario P2Y12 y, con ello, la agregación plaquetaria. Su eficacia se ha establecido en el contexto cardiovascular, y mecanísticamente podría ser aplicable a la hipertensión pulmonar.

La relación con la nueva indicación es teórica: la activación plaquetaria y la trombosis in situ participan en el remodelado vascular pulmonar. Sin embargo, no hay datos directos que respalden el uso de prasugrel en esta enfermedad.

Las dos publicaciones recuperadas tratan sobre la adherencia a clopidogrel en síndrome coronario agudo y sobre la terapia de base en comorbilidades y mortalidad por COVID-19. Ninguna evalúa prasugrel en hipertensión pulmonar, por lo que no refuerzan la hipótesis.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para hipertensión pulmonar.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Cohorte | Current Medical Research and Opinion | Factores asociados con el uso y la adherencia a clopidogrel tras intervención coronaria percutánea en síndrome coronario agudo; no evalúa hipertensión pulmonar. |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Cohorte | Kardiologiia | Influencia de la terapia de base previa a la infección sobre el riesgo de muerte por COVID-19 (registro ACTIVE); no evalúa prasugrel en hipertensión pulmonar. |

---

<!-- review:begin co-lt-20261225-prasugrel-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Prasugrel como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-prasugrel-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20006437 | EFFIENT® 10 MG | TABLETA RECUBIERTA | PRASUGREL | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-prasugrel-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Prasugrel los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | DAIICHI SANKYO BRASIL FARMACÉUTICA LTDA | 1 |
| Descripción ATC | PRASUGREL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-prasugrel-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, trastornos hipotensivos, enfermedades de la coagulación, accidente cerebrovascular y trastornos cerebrovasculares, susceptibilidad a infarto cerebral isquémico, infarto cerebral, lesiones (traumatismos), púrpura trombocitopénica, hemorragia intracraneal, ataque isquémico transitorio e insuficiencia vertebrobasilar.
- **Interacciones farmacológicas:** se identificaron 191 interacciones en total; las más relevantes entre las listadas son:
  - **Mayor:** deferasirox, ibritumomab tiuxetán.
  - **Moderada:** morfina, ácido acetilsalicílico, opio, fenfluramina, dexfenfluramina, sibutramina.
  - **Menor:** antiácidos y antiulcerosos como famotidina, ranitidina, cimetidina, nizatidina y los inhibidores de la bomba de protones (omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol); también bupropión.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para hipertensión pulmonar solo existe una predicción del modelo (L5), sin ensayos clínicos ni literatura pertinente. Además, el perfil de riesgo hemorrágico es relevante. Entre las demás candidatas, la migraña (L3) cuenta con un contexto clínico más sólido (ensayo de fase 3 en curso sobre terapia dirigida al foramen oval permeable, y estudios retrospectivos y piloto con tienopiridinas), pero con evidencia indirecta y no específica de prasugrel; se sugiere tratarla como pregunta de investigación.

<!-- review:begin co-lic-20261105-prasugrel-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registro sanitario vigente en Colombia y el perfil de riesgo hemorrágico es relevante." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-prasugrel-1 -->

**Para avanzar se necesita:**
- Obtener los datos del mecanismo de acción desde DrugBank.
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), indispensable para el cribado de seguridad.
- Realizar estudios preclínicos o clínicos de prasugrel en hipertensión pulmonar antes de considerar cualquier avance.
- Evaluar de forma prioritaria la migraña asociada a foramen oval permeable, verificando si prasugrel forma parte de algún brazo del ensayo NCT07629635 y valorando un estudio específico con prasugrel.

<!-- review:begin co-lic-20261105-prasugrel-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación del registro cancelado (EFFIENT® 10 MG) y la disponibilidad real del fármaco en Colombia. / Realizar estudios preclínicos o clínicos de prasugrel en hipertensión pulmonar antes de considerar cualquier avance." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-prasugrel-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "no hay registro sanitario vigente en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación del registro cancelado (EFFIENT® 10 MG) y la disponibilidad real del fármaco en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-01 | „comercializado como EFFIENT® 10 MG“ → figura en los datos del INVIMA como EFFIENT® 10 MG | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

