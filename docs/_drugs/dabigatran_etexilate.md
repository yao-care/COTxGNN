---
layout: default
title: Dabigatran Etexilate
parent: Solo Predicción del Modelo (L5)
nav_order: 189
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate: nueva indicación predicha, Colangitis esclerosante (nivel de evidencia L5). Indicación original: Dabigatrán etexilato"
monitor_inn: "dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Dabigatrán etexilato: De Anticoagulante Oral a Colangitis Esclerosante
{: .text-alpha }

## Resumen en Una Frase

Dabigatrán etexilato es un anticoagulante oral inhibidor directo de la trombina, registrado en Colombia en cápsulas duras. El modelo TxGNN predice que podría ser efectivo para **colangitis esclerosante**, pero actualmente hay **0 ensayos clínicos** y **1 publicación** (que no evalúa eficacia en esta enfermedad), por lo que la predicción no tiene respaldo clínico.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dabigatrán etexilato (el registro sanitario no detalla una indicación clínica específica) |
| Nueva Indicación Predicha | Colangitis esclerosante |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dabigatran Etexilate (traducción no oficial): «Dabigatrán y sus acilglucurónidos son inhibidores directos y competitivos de la trombina. Debido a que la trombina (serina proteasa) permite la conversión del fibrinógeno en fibrina durante la cascada de la coagulación, su inhibición impide la formación de un trombo.» Texto original en inglés: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), versión del 2026-11-02; consultado el 2026-11-19). Según la información conocida, dabigatrán es un inhibidor directo de la trombina, y su eficacia como anticoagulante está establecida en sus usos aprobados.

Mecanísticamente existe un vínculo plausible pero hipotético: la trombina y la señalización de PAR-1 contribuyen a la inflamación y la fibrosis hepática, por lo que inhibir la trombina podría influir en la fibrosis colestásica propia de la colangitis esclerosante. Sin embargo, no hay estudios que lo confirmen.

La única publicación recuperada (PMID 36906733) trata sobre interacciones farmacológicas de cilofexor, un agonista de FXR, y no sobre dabigatrán ni sobre su eficacia en colangitis esclerosante. El puntaje de 0.9982 es solo una predicción computacional y no constituye evidencia clínica.

Otras predicciones del modelo (hiperlipidemias, hipoalfalipoproteinemia, trastorno de liberación plaquetaria) tienen aún menos sustento mecanístico. En particular, para el trastorno de liberación plaquetaria, un anticoagulante podría agravar el riesgo de sangrado.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para colangitis esclerosante.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | Farmacología (evaluación de interacciones) | Clinical Pharmacokinetics | Evalúa el potencial de interacciones mediadas por citocromo P450 y transportadores de cilofexor, agonista de FXR en desarrollo para esteatohepatitis y colangitis esclerosante primaria. No estudia dabigatrán ni su eficacia. |

---

<!-- review:begin co-lt-20261225-dabigatran_etexilate-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Dabigatran Etexilate como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.0801 Boehringer Ingelheim Investigational Site · 1160.26.0802 Boehringer Ingelheim Investigational Site · 1160.26.0803 Boehringer Ingelheim Investigational Site | 2005-12 |
| [NCT02239120](https://clinicaltrials.gov/study/NCT02239120) | Dabigatran Etexilate for Secondary Stroke Prevention in Patients With Embolic Stroke of Undetermined Source (RE-SPECT ESUS) | Phase 3 | Completed | 5390 | Servicios Médicos Muñoz Solano · Sociedad de Cirugia de Bogota Hospital de San José · Fundación Valle del Lili y 1 centro(s) más | 2014-11-27 – 2018-08-14 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Fundación Clínica Abood Shaio · Fundación Santa Fe de Bogotá · Centro Médico Imbanaco de Cali S.A. y 3 centro(s) más | 2014-07-22 – 2017-06-05 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Clinica Foscal · Fundacion Cardioinfantil - Instituto de Cardiologia | 2013-01 – 2018-03-01 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-dabigatran_etexilate-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20188200 | DAGITRAN® 150 MG CAPSULAS DURAS | CAPSULA DURA | DABIGATRAN ETEXILATO | Vigente |
| 20195074 | DABIFIB® 150 MG CÁPSULA DURA | CAPSULA DURA | DABIGATRAN ETEXILATO | Vigente |
| 20218080 | NORMOLET®110MG CAPSULA DURA | CAPSULA DURA | DABIGATRAN ETEXILATO | Temp. no comerc - Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dabigatran_etexilate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dabigatran Etexilate los datos contienen 3 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 2 |
| Titular del registro | HETERO LABS LIMITED | 1 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED FORMULATION DIVISION. UNIT II | 1 |
| Descripción ATC | DABIGATRAN ETEXILATO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dabigatran_etexilate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: enfermedad de la coagulación sanguínea, anemia, anemia macrocítica y hemorragia intracerebral.
- **Riesgo de sangrado**: al ser un anticoagulante, existe preocupación de que empeore trastornos hemorrágicos, en especial en la predicción de trastorno de liberación plaquetaria.

No se encontraron interacciones farmacológicas en la consulta realizada. Consultar el prospecto para el resto de la información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para colangitis esclerosante se basa solo en el modelo (nivel L5): no hay ensayos clínicos ni literatura que evalúe dabigatrán en esta enfermedad.

<!-- review:begin co-lic-20261105-dabigatran_etexilate-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para colangitis esclerosante se basa solo en el modelo (nivel L5): no hay ensayos clínicos ni literatura que evalúe dabigatrán en esta enfermedad. Además, el producto no tiene registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dabigatran_etexilate-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank
- Advertencias y contraindicaciones del prospecto de INVIMA
- Estudios preclínicos que evalúen la inhibición de trombina/PAR-1 en modelos de fibrosis colestásica
- Revisión sistemática de literatura específica sobre dabigatrán en enfermedades hepatobiliares
- Evaluación de la viabilidad regulatoria

<!-- review:begin co-lic-20261105-dabigatran_etexilate-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluación de la viabilidad regulatoria, dado que no hay registros vigentes en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dabigatran_etexilate-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el producto no tiene registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

