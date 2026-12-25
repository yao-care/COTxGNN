---
layout: default
title: Metronidazol
parent: Solo Predicción del Modelo (L5)
nav_order: 568
evidence_level: L5
indication_count: 10
drugbank_id: DB00916
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
last_modified_at: 2026-12-22
description: "Metronidazol: nueva indicación predicha, neumocistosis (pneumocystosis) (nivel de evidencia L5). Indicación original: METRONIDAZOL"
---

# Metronidazol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Metronidazol: neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Metronidazol es un antibiótico nitroimidazólico con actividad contra protozoarios y bacterias anaerobias, comercializado en Colombia en varias formas farmacéuticas.
El modelo TxGNN predice que podría ser efectivo para **neumocistosis (pneumocystosis)**, pero actualmente **no hay ensayos clínicos** y las **10 publicaciones** recuperadas son revisiones generales y reportes de caso que no demuestran eficacia del metronidazol contra *Pneumocystis*.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | METRONIDAZOL; COMBINACIONES DE IMIDAZOL DERIVADOS; NISTATINA COMBINACIONES; NIFUROXAZIDA |
| Nueva Indicación Predicha | neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metronidazol (traducción no oficial): «El metronidazol, un nitroimidazol, ejerce efectos antibacterianos en un entorno anaerobio contra la mayoría de los anaerobios obligados. Una vez que el metronidazol ingresa en el microorganismo por difusión pasiva y se activa en el citoplasma de las bacterias anaerobias sensibles, se reduce; este proceso incluye donantes intracelulares de transporte de electrones, como la ferredoxina, y la transferencia de un electrón al grupo nitro del metronidazol, lo que conduce a la formación de un radical libre nitroso de vida corta.» Texto original en inglés: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), versión del 2026-11-02; consultado el 2026-12-21). Según la información conocida, el metronidazol es un profármaco nitroimidazólico cuya activación depende de la reducción del grupo nitro en condiciones anaerobias o microaerófilas, lo que explica su acción contra protozoarios y bacterias anaerobias.

Esa dependencia del metabolismo anaerobio hace poco plausible la predicción. *Pneumocystis jirovecii* es un hongo atípico sin un blanco anaerobio conocido sensible al metronidazol. El tratamiento estándar es trimetoprima-sulfametoxazol, con pentamidina o atovacuona como alternativas.

El puntaje del modelo es muy alto, pero es probable que refleje la coocurrencia del metronidazol con fármacos antiprotozoarios y con el contexto de infecciones oportunistas asociadas al VIH, más que un vínculo terapéutico real. Esta predicción debe considerarse un artefacto computacional hasta que haya datos independientes.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna publicación estudia directamente el metronidazol en neumocistosis. Se listan las más relevantes por tipo de estudio.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Revisión | Mayo Clinic Proceedings | Revisión general de antiparasitarios; no evalúa metronidazol en neumocistosis |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | American Family Physician | Metronidazol para amebiasis y tricomoniasis; la neumonía por *Pneumocystis* se trata con trimetoprima-sulfametoxazol |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clinical Pharmacy | Tratamiento de complicaciones infecciosas del SIDA, con *P. carinii* como la más frecuente |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Revisión | Clinical Pharmacokinetics | Justificación farmacocinética de la terapia antiprotozoaria |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Revisión | Topics in Antiviral Medicine | Infecciones oportunistas asociadas al VIH que siguen siendo relevantes |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Revisión | Reviews of Infectious Diseases | Crítica de ensayos de profilaxis antimicrobiana |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Reporte de caso | American Review of Respiratory Disease | Neumonía por *P. carinii* y citomegalovirus en un adulto previamente tratado con metronidazol y tetraciclina por diarrea |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Reporte de caso | Kansenshogaku Zasshi | Dos pacientes con SIDA; metronidazol usado para amebiasis, no para neumocistosis |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | Reporte de caso | Journal of the Formosan Medical Association | Perforación de colon por citomegalovirus y amebiasis en un paciente con SIDA; sin relación con neumocistosis |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | Reporte de caso | Journal of Medical Case Reports | Absceso cerebeloso por *Streptococcus intermedius* y sarcoidosis; fuera de tema |

<!-- review:begin co-lt-20261225-metronidazol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Metronidazol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00805558](https://clinicaltrials.gov/study/NCT00805558) | Comparison of Moxifloxacin With Ciprofloxacin/Metronidazole on Patients With Chronic Periodontitis | Phase 4 | Completed | 76 | Faculta Nacional de Salud Publica Universidad de Antioquia | 2009-02 – 2010-04 |
| [NCT00719420](https://clinicaltrials.gov/study/NCT00719420) | Clarithromycin, Amoxicillin, and Metronidazole Based Regimens to Treat Helicobacter Pylori Infections in Colombia | Phase 3 | Completed | 151 | Universidad del Valle | 2006-04 – 2007-02 |
| [NCT02236403](https://clinicaltrials.gov/study/NCT02236403) | Treatment of Demodex Blepharitis With Ivermectin Gel 0.1% Plus Metronidazole 1% | Phase 3 | Completed | 60 | Hospital de Engativa | 2014-10 – 2015-01 |
| [NCT03917134](https://clinicaltrials.gov/study/NCT03917134) | Prevention of Vaginal Cellulitis or Vaginal Cuff Abscess After Laparoscopic Hysterectomy | N/A | Unknown | 600 | Clinica del prado · Clínica comfamiliar pereira | 2019-05-01 – 2020-01-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-metronidazol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980496 | METRONIDAZOL 500 MG TABLETAS | TABLETA | METRONIDAZOL | Vigente |
| 1983837 | METRONIDAZOL 500 MG OVULOS | OVULO | METRONIDAZOL | Vigente |
| 19908154 | GYNOFLOR® CREMA VAGINAL | CREMA VAGINAL | COMBINACIONES DE IMIDAZOL DERIVADOS | Vigente |
| 19924454 | FLAGYL® ÓVULOS VAGINALES | OVULO | NISTATINA COMBINACIONES | Vigente |
| 19934637 | METARSAL N CAPSULAS | CAPSULA DURA | COMBINACIONES DE IMIDAZOL DERIVADOS | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

La lista de registros puede ser parcial: hay al menos 20 registros sanitarios y 18 de los listados están vigentes.

<!-- review:begin co-lf-20261225-metronidazol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Metronidazol los datos contienen 20 registro(s): 18 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 4 |
| Forma farmacéutica | OVULO | 4 |
| Forma farmacéutica | CAPSULA DURA | 4 |
| Forma farmacéutica | CREMA VAGINAL | 2 |
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | PATMAR S.A. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S | 1 |
| Titular del registro | LABORATORIOS BUSSIE S.A | 1 |
| Titular del registro | LABORATORIOS BAGO DE COLOMBIA S.A.S. | 1 |
| Titular del registro | otros 11 valor(es) | 11 |
| Descripción ATC | METRONIDAZOL | 10 |
| Descripción ATC | COMBINACIONES DE IMIDAZOL DERIVADOS | 5 |
| Descripción ATC | NISTATINA COMBINACIONES | 2 |
| Descripción ATC | NIFUROXAZIDA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-metronidazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni con estudios que evalúen el metronidazol en neumocistosis, y el mecanismo del fármaco no es compatible con el organismo causal. Existen terapias estándar eficaces, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del metronidazol, incluida cualquier actividad frente a *Pneumocystis*
- Estudios preclínicos in vitro o in vivo que demuestren actividad contra *Pneumocystis jirovecii*
- Información de seguridad del prospecto de INVIMA (advertencias y contraindicaciones)
- Comparación con el tratamiento estándar antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

