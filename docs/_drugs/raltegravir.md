---
layout: default
title: Raltegravir
parent: Evidencia Moderada (L3-L4)
nav_order: 545
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-23
monitor_inn: "RALTEGRAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Raltegravir: nueva indicación predicha, Simian immunodeficiency virus infection (nivel de evidencia L4). Indicación original: RALTEGRAVIR"
---

# Raltegravir
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Raltegravir: Simian immunodeficiency virus infection
{: .text-alpha }

## Resumen en Una Frase

Raltegravir es un inhibidor de la integrasa del VIH-1 (inhibidor de la transferencia de cadena de la integrasa, INSTI), comercializado en Colombia bajo la marca Isentress®. El registro sanitario no detalla la indicación y solo repite el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para la **infección por virus de inmunodeficiencia simia (SIV)**, pero no hay ensayos clínicos y la evidencia disponible son **15 publicaciones**, casi todas preclínicas (macacos y estudios in vitro).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RALTEGRAVIR |
| Nueva Indicación Predicha | Simian immunodeficiency virus infection |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Raltegravir (traducción no oficial): «El raltegravir es un fármaco antiviral contra el VIH-1. […] El raltegravir inhibe la actividad catalítica de la integrasa del VIH-1, una enzima codificada por el VIH-1 que es necesaria para la replicación viral. La inhibición de la integrasa impide la inserción covalente, o integración, del ADN lineal no integrado del VIH-1 en el genoma de la célula huésped, lo que impide la formación del provirus del VIH-1.» Texto original en inglés: "Raltegravir is an HIV-1 antiviral drug. […] Raltegravir inhibits the catalytic activity of HIV-1 integrase, an HIV-1 encoded enzyme that is required for viral replication. Inhibition of integrase prevents the covalent insertion, or integration, of unintegrated linear HIV-1 DNA into the host cell genome preventing the formation of the HIV-1 provirus." ([DailyMed: Isentress (raltegravir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e659505-c902-4906-9461-1cc83e2236d2), versión del 2026-09-16; consultado el 2026-11-19). Según la información conocida, raltegravir es un inhibidor de la integrasa del VIH-1 (INSTI): bloquea la integración del ADN viral en el genoma de la célula huésped, un paso esencial de la replicación de los retrovirus.

La integrasa del SIV es estructural y funcionalmente muy similar a la del VIH-1, por lo que es plausible que el fármaco inhiba la replicación del SIV. La literatura preclínica lo respalda: la respuesta del SIVmac251 a raltegravir, el perfil de resistencia a los INSTI en SIV y varios estudios en macacos rhesus infectados.

Hay que matizar el alcance de la predicción. La infección por SIV es una enfermedad de modelo animal, no una indicación clínica humana, y el fármaco ya se usa contra el VIH-1 en humanos. Su valor traslacional es, por tanto, el de un **modelo de investigación** y no el de una nueva indicación para pacientes. Las otras dos predicciones (síndrome de inmunodeficiencia adquirida felina y un trastorno del neurodesarrollo con marcha atáxica) carecen de ensayos y literatura. La segunda no tiene un vínculo mecanístico plausible y probablemente es un artefacto del modelo TxGNN (aprendizaje profundo).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Todos los estudios son preclínicos (macacos o in vitro). No se identificaron ECA ni revisiones. Se listan los más relevantes.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20233398](https://pubmed.ncbi.nlm.nih.gov/20233398/) | 2010 | Preclínico (macaco) | Retrovirology | Régimen con dos inhibidores de la transcriptasa inversa y raltegravir en macacos infectados con SIVmac251; base de un nuevo tratamiento y modelo animal de persistencia lentiviral |
| [29643246](https://pubmed.ncbi.nlm.nih.gov/29643246/) | 2018 | Preclínico (macaco) | Journal of Virology | Dinámica de círculos 2-LTR en macacos tratados con un inhibidor de la integrasa, con y sin células CD8+ |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Preclínico (macaco) | PLoS Pathogens | Régimen antirretroviral muy intensificado que logra supresión viral prolongada y restringe el reservorio en un modelo de sida simio |
| [29466356](https://pubmed.ncbi.nlm.nih.gov/29466356/) | 2018 | Preclínico (macaco) | PLoS One | Aparición de mutaciones de resistencia en macacos con terapia no supresora (tenofovir/emtricitabina más raltegravir) |
| [24622515](https://pubmed.ncbi.nlm.nih.gov/24622515/) | 2014 | Preclínico (macaco) | Science Translational Medicine | Protección postexposición de macacos frente a infección vaginal por SHIV con inhibidores de la integrasa tópicos |
| [24920794](https://pubmed.ncbi.nlm.nih.gov/24920794/) | 2014 | Preclínico (in vitro) | Journal of Virology | Efecto de mutaciones de resistencia del VIH-1 introducidas en SIVmac239 sobre la sensibilidad a INSTI |
| [26378179](https://pubmed.ncbi.nlm.nih.gov/26378179/) | 2015 | Preclínico (in vitro) | Journal of Virology | Perfiles de resistencia a INSTI en SIVmac239 obtenidos en cultivo celular |
| [25583721](https://pubmed.ncbi.nlm.nih.gov/25583721/) | 2015 | Preclínico (in vitro) | Antimicrobial Agents and Chemotherapy | VIH simio-trópico como modelo para estudiar resistencia a inhibidores de la integrasa |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Preclínico (in vivo) | mBio | Las infecciones lentivirales persisten en el cerebro a pesar de una terapia antirretroviral eficaz |
| [32166319](https://pubmed.ncbi.nlm.nih.gov/32166319/) | 2020 | Preclínico (in vitro) | Clinical Infectious Diseases | Dolutegravir y raltegravir muestran efectos proadipogénicos y profibróticos e inducen resistencia a la insulina en tejido adiposo humano/simio |

---

<!-- review:begin co-lt-20261225-raltegravir-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Raltegravir como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01384734](https://clinicaltrials.gov/study/NCT01384734) | HIV Attachment Inhibitor to Treat Human Immunodeficiency Virus 1 (HIV-1) Infections | Phase 2 | Completed | 254 | GSK Investigational Site | 2011-07-26 – 2017-05-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-raltegravir-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20060995 | ISENTRESS® TABLETAS MASTICABLES 25 MG | TABLETA MASTICABLE | RALTEGRAVIR | Vigente |
| 20082552 | ISENTRESS® GRÁNULOS PARA SUSPENSIÓN ORAL 100 MG | GRANULOS | RALTEGRAVIR | Vigente |
| 20152990 | ISENTRESS® 600 MG TABLETAS | TABLETA RECUBIERTA | RALTEGRAVIR | Temp. no comerc - Vigente |
| 20210081 | NEOVIR ® 400 | TABLETA RECUBIERTA | RALTEGRAVIR | Temp. no comerc - Vigente |
| 19988423 | ISENTRESS® 400 MG | TABLETA RECUBIERTA | RALTEGRAVIR | Perdida Fuerza Ejec |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-raltegravir-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Raltegravir los datos contienen 5 registro(s): 2 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA MASTICABLE | 1 |
| Forma farmacéutica | GRANULOS | 1 |
| Titular del registro | MERCK SHARP & DOHME LLC | 2 |
| Descripción ATC | RALTEGRAVIR | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-raltegravir-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: miopatía, enfermedad muscular, enfermedad del músculo esquelético, parálisis periódica familiar, rabdomiólisis y fascitis nodular.
- **Interacciones farmacológicas**: se identificaron 36 interacciones; entre las principales:
  - **Mayor**: sulfato de zinc, acetato de zinc, hidróxido de aluminio y carbonato de calcio (probablemente por quelación, que reduce la absorción del fármaco).
  - **Moderada**: óxido, sulfato y cloruro de magnesio, y orlistat.
  - **Menor**: antiácidos e inhibidores de la bomba de protones y antagonistas H2 (famotidina, ranitidina, cimetidina, nizatidina, omeprazol, lansoprazol, pantoprazol, esomeprazol, rabeprazol, dexlansoprazol), pioglitazona y dexametasona.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia es exclusivamente preclínica (L4) y la infección por SIV es un modelo animal, no una indicación humana. El valor de la predicción es como herramienta de investigación, no como nueva indicación clínica.

<!-- review:begin co-lic-20261105-raltegravir-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El valor de la predicción es como herramienta de investigación, no como nueva indicación clínica. Además, los dos registros sanitarios colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-raltegravir-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones
- Complementar los datos del mecanismo de acción desde DrugBank
- Definir si el objetivo es una indicación humana o un uso como modelo de investigación en primates no humanos
- Si hay interés en una indicación humana, priorizar otras predicciones con relevancia clínica, ya que las otras dos candidatas carecen de respaldo

<!-- review:begin co-lic-20261105-raltegravir-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar el estado real de comercialización en Colombia, ya que los registros cancelados podrían reflejar un problema de datos / Obtener el prospecto de INVIMA con advertencias y contraindicaciones" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-raltegravir-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios colombianos están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar el estado real de comercialización en Colombia, ya que los registros cancelados podrían reflejar un problema de datos" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Isentress (raltegravir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e659505-c902-4906-9461-1cc83e2236d2) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

