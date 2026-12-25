---
layout: default
title: Tenofovir Disoproxil
parent: Solo Predicción del Modelo (L5)
nav_order: 613
drugbank_id: DB00300
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-25
description: "Tenofovir Disoproxil: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (nivel de evidencia L5). Indicación original: Tenofovir disoproxil y emtricitabina"
monitor_inn: "Tenofovir disoproxil"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Tenofovir Disoproxil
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

## Tenofovir disoproxil: De Infección por VIH (combinaciones antirretrovirales) a Síndrome de Inmunodeficiencia Adquirida Felina
{: .text-alpha }

## Resumen en Una Frase

Tenofovir disoproxil es un inhibidor nucleotídico de la transcriptasa inversa, registrado en Colombia solo o en combinación con emtricitabina y efavirenz (esquemas antirretrovirales).
El modelo TxGNN predice que podría ser efectivo para el **síndrome de inmunodeficiencia adquirida felina**, aunque se trata de una indicación veterinaria y no de una enfermedad humana.
La evidencia es limitada: **0 ensayos clínicos** y **1 publicación** directamente relacionada (un estudio en gatos), además de literatura preclínica en primates no humanos para una indicación vecina (infección por el virus de inmunodeficiencia simia).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tenofovir disoproxil y emtricitabina (el registro sanitario no detalla una enfermedad; corresponde a esquemas antirretrovirales) |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tenofovir Disoproxil (traducción no oficial): «El fumarato de disoproxilo de tenofovir es un fármaco antiviral. […] El fumarato de disoproxilo de tenofovir es un análogo diéster de fosfonato de nucleósido acíclico del monofosfato de adenosina. El fumarato de disoproxilo de tenofovir requiere una hidrólisis inicial del diéster para su conversión en tenofovir y fosforilaciones posteriores por enzimas celulares para formar difosfato de tenofovir (TFV-DP), un terminador de cadena obligado.» Texto original en inglés: "Tenofovir disoproxil fumarate is an antiviral drug. […] Tenofovir disoproxil fumarate is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate. Tenofovir disoproxil fumarate requires initial diester hydrolysis for conversion to tenofovir and subsequent phosphorylations by cellular enzymes to form tenofovir diphosphate (TFV-DP), an obligate chain terminator." ([DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418), versión del 2025-02-18; consultado el 2026-11-19). Según la información farmacológica conocida, el tenofovir disoproxil es un profármaco del tenofovir, que tras convertirse dentro de la célula en tenofovir difosfato inhibe la transcriptasa inversa de retrovirus. Su eficacia en la infección por VIH está establecida, y mecanísticamente podría ser aplicable a otros lentivirus.

El virus de inmunodeficiencia felina (FIV) es un lentivirus muy cercano al VIH y codifica su propia transcriptasa inversa, por lo que existe un vínculo mecanístico plausible. Sin embargo, el único estudio disponible (PMID 37112803, 2023) evaluó una terapia antirretroviral combinada (dolutegravir, tenofovir y emtricitabina) en gatos infectados. Al ser una combinación, no es posible aislar la contribución específica del tenofovir, y el resumen disponible está incompleto.

Es importante subrayar que esta indicación es veterinaria y no constituye un objetivo terapéutico humano. La segunda predicción (infección por virus de inmunodeficiencia simia) cuenta con múltiples estudios en macacos que respaldan la profilaxis con tenofovir disoproxil, pero esos datos sirven como apoyo indirecto a la indicación ya establecida en VIH y no como evidencia nueva de reposicionamiento.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la indicación principal (síndrome de inmunodeficiencia adquirida felina):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Estudio animal (veterinario) | Viruses | Evaluó la farmacocinética y los resultados clínicos de una terapia antirretroviral combinada (dolutegravir, tenofovir, emtricitabina) en gatos infectados con FIV; no se puede aislar el papel del tenofovir |

Evidencia de apoyo indirecto de la segunda predicción (infección por virus de inmunodeficiencia simia), solo preclínica y de revisión:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14557287](https://pubmed.ncbi.nlm.nih.gov/14557287/) | 2003 | Revisión | Clin Microbiol Rev | Los fosfonatos de nucleósidos acíclicos (cidofovir, adefovir, tenofovir) son eficaces in vitro e in vivo contra virus ADN y retrovirus |
| [20874040](https://pubmed.ncbi.nlm.nih.gov/20874040/) | 2010 | Revisión | Pharmacotherapy | Profilaxis preexposición sistémica para VIH |
| [22964889](https://pubmed.ncbi.nlm.nih.gov/22964889/) | 2012 | Revisión | Curr Opin HIV AIDS | Lecciones de modelos animales de profilaxis antirretroviral |
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | Preclínico (macacos) | J Infect Dis | La quimioprofilaxis con TDF dio protección parcial frente a exposiciones repetidas a SHIV |
| [16810108](https://pubmed.ncbi.nlm.nih.gov/16810108/) | 2006 | Preclínico (macacos infantes) | J Acquir Immune Defic Syndr | Evaluación de TDF oral y tenofovir tópico GS-7340 frente a desafíos orales repetidos con SIV |
| [12404171](https://pubmed.ncbi.nlm.nih.gov/12404171/) | 2002 | Preclínico (macacos infantes) | J Infect Dis | TDF tópico en dosis bajas para proteger a macacos infantes de exposiciones orales a SIV |
| [24043812](https://pubmed.ncbi.nlm.nih.gov/24043812/) | 2013 | Preclínico (macacos) | PNAS | Un anillo intravaginal liberador de TDF protegió completamente a macacos de múltiples desafíos vaginales con SHIV |
| [23633402](https://pubmed.ncbi.nlm.nih.gov/23633402/) | 2013 | Preclínico (macacos) | J Infect Dis | Eficacia profiláctica de FTC/TDF oral frente a un SHIV resistente a tenofovir (mutación K65R) |
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | Preclínico (macacos) | J Infect Dis | FTC/TDF previno la infección vaginal por SHIV en macacos con coinfección por Chlamydia y Trichomonas |
| [21896911](https://pubmed.ncbi.nlm.nih.gov/21896911/) | 2011 | Estudio clínico | Antimicrob Agents Chemother | Farmacocinética y seguridad de TDF y TDF-emtricitabina en dosis única en mujeres embarazadas con VIH y sus bebés |

---

<!-- review:begin co-lt-20261225-tenofovir_disoproxil-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Tenofovir Disoproxil como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01003990](https://clinicaltrials.gov/study/NCT01003990) | Roll-Over Protocol To Provide Atv And/Or Truvada For Extended Access | Phase 3 | Completed | 710 | Local Institution | 2002-10 – 2016-02 |
| [NCT04359095](https://clinicaltrials.gov/study/NCT04359095) | Effectiveness and Safety of Medical Treatment for SARS-CoV-2 (COVID-19) in Colombia | Phase 2/3 | Completed | 650 | Clinica santa Maria del lago · Clínica Reina Sofía · Fundacion Cardio Infantil y 3 centro(s) más | 2020-08-18 – 2021-06-30 |
| [NCT01489046](https://clinicaltrials.gov/study/NCT01489046) | Safety, Efficacy and Dose-response Study of BMS-986001 in Subjects With HIV-1 Infection Who Are Treatment-naive | Phase 2 | Terminated | 297 | Local Institution | 2011-02 – 2014-07 |
| [NCT01384734](https://clinicaltrials.gov/study/NCT01384734) | HIV Attachment Inhibitor to Treat Human Immunodeficiency Virus 1 (HIV-1) Infections | Phase 2 | Completed | 254 | GSK Investigational Site | 2011-07-26 – 2017-05-12 |
| [NCT02386098](https://clinicaltrials.gov/study/NCT02386098) | Strategy-confirming Study of BMS-955176 to Treat HIV-1 Infected Treatment-experienced Adults | Phase 2 | Terminated | 86 | GSK Investigational Site | 2015-07-08 – 2017-06-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 5 registros; la tabla muestra 5, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-tenofovir_disoproxil-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20009816 | TRUVADA® 300/200 | TABLETA RECUBIERTA | TENOFOVIR DISOPROXIL Y EMTRICITABINA | Vigente |
| 20043884 | EMTRICITABINA 200 MG Y TENOFOVIR DISOPROXIL FUMARATO 300MG | TABLETA RECUBIERTA | TENOFOVIR DISOPROXIL Y EMTRICITABINA | Vigente |
| 20054501 | COMPLERA® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | EMTRICITABINA. TENOFOVIR DISOPROXIL Y RILPIVIRINA | Vigente |
| 20061503 | STRIBILD® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | EMTRICITABINA. TENOFOVIR DISOPROXIL. ELVITEGRAVIR Y COBICISTAT | Vigente |
| 20063471 | FOVIREM® | TABLETA CUBIERTA CON PELICULA | TENOFOVIR DISOPROXIL Y EMTRICITABINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tenofovir_disoproxil-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tenofovir Disoproxil los datos contienen 20 registro(s): 15 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 11 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 4 |
| Titular del registro | GILEAD SCIENCES. INC. | 3 |
| Titular del registro | HETERO LABS LIMITED | 3 |
| Titular del registro | CIPLA LTD | 2 |
| Titular del registro | THE LABS S.A.S. | 2 |
| Titular del registro | AUROBINDO PHARMA LIMITED | 1 |
| Titular del registro | AUROBINDO PHARMA LIMITED UNIT VII | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | TENOFOVIR DISOPROXIL Y EMTRICITABINA | 7 |
| Descripción ATC | EFAVIRENZ. TENOFOVIR DISOPROXIL Y EMTRICITABINA | 4 |
| Descripción ATC | TENOFOVIR DISOPROXIL | 2 |
| Descripción ATC | EMTRICITABINA. TENOFOVIR DISOPROXIL Y RILPIVIRINA | 1 |
| Descripción ATC | otros 1 valor(es) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tenofovir_disoproxil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento del modelo** (no provienen del prospecto): síndrome de QT largo (incluida la forma familiar), torsades de pointes, insuficiencia hepática, enfermedad hepática, hígado graso y esteatohepatitis no alcohólica, enfermedad renal, síndrome de Fanconi, acidosis láctica, hipofosfatemia, osteomalacia, raquitismo, hipertrigliceridemia, obesidad, infección por virus de la hepatitis C, epilepsia, trastornos de ansiedad y otros trastornos psiquiátricos, y enfermedad de la vesícula biliar. Esta lista debe interpretarse con cautela y verificarse contra el prospecto oficial.
- **Interacciones farmacológicas**: no se encontraron datos de interacciones en la consulta realizada.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación predicha es veterinaria (FIV), con un único estudio animal de combinación que no permite aislar el efecto del tenofovir, y no hay ensayos clínicos. Además, el medicamento figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia), y faltan los datos de seguridad del prospecto, lo que bloquea un tamizaje de seguridad.

<!-- review:begin co-lic-20261201p-tenofovir_disoproxil-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, el medicamento está comercializado en Colombia con 15 registros sanitarios vigentes, y faltan los datos de seguridad del prospecto, lo que bloquea un tamizaje de seguridad." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201p-tenofovir_disoproxil-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir si existe un objetivo humano relevante, dado que las predicciones principales son veterinarias o de modelo animal.
- Las demás predicciones (trastorno del neurodesarrollo raro e hiperlipidemia combinada familiar obsoleta) carecen de vínculo mecanístico y de evidencia, por lo que no se recomienda priorizarlas.

<!-- review:begin co-lic-20261031-tenofovir_disoproxil-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria (registros cancelados) y la viabilidad de comercialización en Colombia. / Las demás predicciones (trastorno del neurodesarrollo raro e hiperlipidemia combinada familiar obsoleta) carecen de vínculo mecanístico y de evidencia, por lo que no se recomienda priorizarlas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-tenofovir_disoproxil-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registros cancelados) y la viabilidad de comercialización en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 4 → 16 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418) |
| 2026-12-01 | „comercializado con 15 registros vigentes“ → figura en los datos del INVIMA; estado en el Resumen rápido y la tabla | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 5 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

