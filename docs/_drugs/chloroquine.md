---
layout: default
title: Chloroquine
parent: Solo Predicción del Modelo (L5)
nav_order: 152
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-23
description: "Chloroquine: nueva indicación predicha, Artritis idiopática juvenil poliarticular con factor reumatoide positivo (nivel de evidencia L5). Indicación original: No especificada en los registros"
monitor_inn: "chloroquine"
predicted_indications: ["rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis", "juvenile chronic polyarthritis", "juvenile idiopathic arthritis"]
---

# Chloroquine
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

## Cloroquina: De Indicación Original (no especificada) a Artritis Idiopática Juvenil Poliarticular con Factor Reumatoide Positivo
{: .text-alpha }

## Resumen en Una Frase

La cloroquina es un antimalárico con actividad inmunomoduladora; en Colombia sus registros sanitarios no detallan una indicación específica.
El modelo TxGNN predice que podría ser efectiva para **artritis idiopática juvenil poliarticular con factor reumatoide positivo**,
pero actualmente hay **0 ensayos clínicos** y solo **1 publicación** relacionada, que además trata de otro fármaco (leflunomida), por lo que la evidencia directa es nula.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (el texto registrado solo dice "CLOROQUINA") |
| Nueva Indicación Predicha | Artritis idiopática juvenil poliarticular con factor reumatoide positivo |
| Puntaje de Predicción TxGNN | 0.9941 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Chloroquine (traducción no oficial): «La cloroquina, una 4-aminoquinolina, es un agente antiprotozoario. Se desconoce el mecanismo preciso por el cual la cloroquina ejerce su actividad. La cloroquina puede ejercer su efecto contra las especies de Plasmodium concentrándose en las vesículas ácidas del parásito e inhibiendo la polimerización del hemo.» Texto original en inglés: "Chloroquine, a 4-aminoquinoline, is an anti-protozoal agent. The precise mechanism by which chloroquine exhibits activity is not known. Chloroquine, may exert its effect against Plasmodium species by concentrating in the acid vesicles of the parasite and by inhibiting polymerization of heme." ([DailyMed: chloroquine phosphate prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c69e2b-211b-4746-9f3a-f86d36520570), versión del 2026-10-21; consultado el 2026-11-19). Según la información conocida, la cloroquina es un antimalárico con efectos inmunomoduladores: inhibe la acidificación lisosomal y la autofagia, reduce la presentación de antígenos, disminuye la señalización de los receptores TLR y la producción de citocinas proinflamatorias.

Estas acciones son plausibles en la artritis autoinmune. Los antimaláricos (cloroquina e hidroxicloroquina) se han usado históricamente como antirreumáticos de acción lenta, incluida la artritis juvenil. Por ello, mecanísticamente podría ser aplicable a esta indicación.

Sin embargo, el puntaje alto de TxGNN es solo una predicción computacional. La única publicación recuperada para esta indicación específica estudia leflunomida, no cloroquina, por lo que no aporta respaldo directo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24334641](https://pubmed.ncbi.nlm.nih.gov/24334641/) | 2014 | Cohorte prospectiva | The Journal of Rheumatology | Experiencia clínica a largo plazo con leflunomida en artritis idiopática juvenil; no evalúa cloroquina |

Para la indicación general de artritis idiopática juvenil (predicciones relacionadas de rango 3 y 4) existen revisiones históricas que mencionan a la cloroquina como fármaco modificador de la enfermedad (p. ej., [PMID 2047820](https://pubmed.ncbi.nlm.nih.gov/2047820/), 1991, y [PMID 7409700](https://pubmed.ncbi.nlm.nih.gov/7409700/), 1980), así como un reporte de caso de bloqueo auriculoventricular de tercer grado bajo cloroquina ([PMID 9523387](https://pubmed.ncbi.nlm.nih.gov/9523387/), 1998). No se identificaron ensayos controlados de cloroquina en esta población.

---

<!-- review:begin co-lt-20261225-chloroquine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Chloroquine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02216123](https://clinicaltrials.gov/study/NCT02216123) | Study to Assess the Incidence of Hemolysis, Safety, and Efficacy of Tafenoquine (SB-252263, WR238605) Versus Primaquine in Subjects With Plasmodium Vi… | Phase 3 | Completed | 251 | GSK Investigational Site | 2015-04-30 – 2016-11-04 |
| [NCT04627467](https://clinicaltrials.gov/study/NCT04627467) | Prevention With Chloroquine in Health Personnel Exposed to Infection With Coronavirus Disease 2019 (COVID-19) (TS-COVID) | Phase 2 | Completed | 3217 | Fundacion Valle del Lili | 2020-03-28 – 2021-09-30 |
| [NCT00282919](https://clinicaltrials.gov/study/NCT00282919) | A Three Day Trial of Azithromycin Plus Chloroquine for the Treatment of Uncomplicated Plasmodium Falciparum Malaria | Phase 2 | Completed | 110 | Pfizer Investigational Site | 2006-03 – 2008-02 |
| [NCT02563496](https://clinicaltrials.gov/study/NCT02563496) | A Pharmacokinetics, Safety and Efficacy Study of Tafenoquine (TQ) in Pediatric Subjects With Plasmodium Vivax (P. Vivax) Malaria | Phase 2 | Completed | 60 | GSK Investigational Site | 2017-02-06 – 2020-02-17 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-chloroquine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19973372 | CLOROQUINA FOSFATO 250MG | TABLETA | CLOROQUINA | Vigente |
| 20305885 | CLOROQUINA TABLETAS 150 MG | TABLETA | CLOROQUINA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-chloroquine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Chloroquine los datos contienen 2 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | HUMAX PHARMACEUTICAL S.A. | 1 |
| Descripción ATC | CLOROQUINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-chloroquine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: epilepsia, porfiria (hereditaria y del metabolismo de porfirinas), enfermedad hepática, enfermedad de la vesícula biliar, enfermedades oculares y de la retina (retinitis, escotoma, trastornos de la visión, ceguera), trastornos de la audición, psoriasis y parapsoriasis, neutropenia, agranulocitosis y leucopenia, anemia (incluida macrocítica), deficiencia de G6PD, enfermedad por depósito de glucógeno, cistinuria, galactosemia y abuso o dependencia de sustancias.
- **Interacciones Farmacológicas**: se registran 467 interacciones. Entre las de nivel **mayor** figuran agalsidasa beta, bupropión, cisaprida, claritromicina, dolasetrón y granisetrón (varias con riesgo de prolongación del QT). Entre las de nivel moderado: famotidina, loperamida, aprepitant, metronidazol, antiácidos (hidróxido de aluminio, carbonato de calcio), cimetidina, sulfonilureas (glimepirida, glipizida, glibenclamida, clorpropamida, acetohexamida) e insulina humana (riesgo de hipoglucemia).
- **Señales de la literatura**: un caso de bloqueo AV completo y un caso de vitiligo asociados a cloroquina; la toxicidad cardíaca y ocular exige especial cautela en población pediátrica.

Para advertencias y contraindicaciones del prospecto, consultar el inserto aprobado por INVIMA.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo computacional (L5), sin ensayos clínicos y sin literatura que evalúe cloroquina en esta indicación. Además, existen señales de toxicidad cardíaca y ocular relevantes en niños.

<!-- review:begin co-lic-20261105-chloroquine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los registros en Colombia están cancelados y existen señales de toxicidad cardíaca y ocular relevantes en niños." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-chloroquine-1 -->

**Para avanzar se necesita:**
- Revisión de literatura dirigida a cloroquina/hidroxicloroquina en artritis idiopática juvenil (preferiblemente ensayos controlados).
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones.
- Confirmar el mecanismo de acción en DrugBank.
- Evaluar la viabilidad regulatoria y comparar con la hidroxicloroquina, de perfil de seguridad más favorable.
- Plan de seguridad pediátrica (monitoreo oftalmológico, cardíaco y hematológico).

<!-- review:begin co-lic-20261105-chloroquine-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Evaluar la viabilidad regulatoria, dado que no hay registros vigentes en Colombia, y comparar con la hidroxicloroquina, de perfil de seguridad más favorable." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-chloroquine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "los registros en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Evaluar la viabilidad regulatoria, dado que no hay registros…» → «Evaluar la viabilidad regulatoria y comparar con la hidroxic…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: chloroquine phosphate prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c69e2b-211b-4746-9f3a-f86d36520570) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

