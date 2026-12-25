---
layout: default
title: Ritonavir
parent: Evidencia Moderada (L3-L4)
nav_order: 567
evidence_level: L4
indication_count: 3
last_modified_at: 2026-11-25
monitor_inn: "RITONAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Ritonavir: nueva indicación predicha, Simian immunodeficiency virus infection (nivel de evidencia L4). Indicación original: ATAZANAVIR+RITONAVIR"
---

# Ritonavir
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

## Ritonavir: Simian immunodeficiency virus infection
{: .text-alpha }

## Resumen en Una Frase

Ritonavir es un inhibidor de la proteasa del VIH-1 que se utiliza como potenciador farmacocinético, y en Colombia tiene registros sanitarios de ritonavir como principio activo único y en combinación con otros inhibidores de la proteasa (lopinavir, atazanavir o darunavir).
El modelo TxGNN predice que podría ser efectivo para la **infección por virus de inmunodeficiencia simia (SIV)**, con **0 ensayos clínicos** y **10 publicaciones** (en su mayoría estudios preclínicos en macacos y estudios in vitro) que actualmente respaldan esta dirección.
Cabe aclarar que el SIV es un modelo animal del VIH, por lo que no constituye una nueva indicación terapéutica en humanos.

<!-- review:begin co-lic-20261125c-ritonavir-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "y en Colombia sus registros sanitarios corresponden a combinaciones con atazanavir o darunavir." Corregido según los datos del INVIMA (Código Único de Medicamentos): además de las combinaciones con atazanavir o darunavir, hay registros de ritonavir solo (cápsulas y tabletas) y de lopinavir + ritonavir. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125c-ritonavir-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ATAZANAVIR+RITONAVIR; COMBINACIONES (RITONAVIR Y DARUNAVIR); DARUNAVIR Y RITONAVIR; DARUNAVIR + RITONAVIR |
| Nueva Indicación Predicha | Simian immunodeficiency virus infection |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción del fármaco. Según la información conocida, ritonavir es un inhibidor de la proteasa del VIH-1 y un inhibidor de CYP3A4, usado como potenciador farmacocinético de otros antirretrovirales. Su uso en VIH-1 está establecido y en Colombia está registrado como principio activo único y en combinación con lopinavir, atazanavir o darunavir.

<!-- review:begin co-lic-20261125c-ritonavir-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Su uso en VIH-1 está establecido y en Colombia se registró en combinación con atazanavir y darunavir." Corregido según los datos del INVIMA (Código Único de Medicamentos): además de las combinaciones con atazanavir y darunavir, hay registros de ritonavir solo y de lopinavir + ritonavir. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125c-ritonavir-2 -->

El SIV es un lentivirus muy cercano al VIH y posee una proteasa homóloga, por lo que la actividad de los inhibidores de proteasa es plausible. Un estudio in vitro mostró que el SIVmac239 es inhibido por ritonavir con una concentración efectiva 50% de aproximadamente 13 nM, frente a 25 nM para el VIH-1 (PMID 12709355). También existen estudios en macacos con regímenes antirretrovirales combinados, uno de ellos con lopinavir/ritonavir (PMID 12951220).

Es importante interpretar esto con cautela: el SIV es un modelo animal del VIH, de modo que la evidencia respalda la relevancia del modelo y no una nueva indicación en humanos. Además, no se pudo confirmar el papel específico de ritonavir en cada estudio, ya que varios evalúan regímenes combinados.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | SIVmac239 es inhibido por indinavir, saquinavir y ritonavir (CE50 de ritonavir ≈ 13 nM vs. 25 nM en VIH-1) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antivir Ther | Evaluación de la actividad de 16 fármacos aprobados frente a VIH-2, SIV y SHIV |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Preclínico (modelo animal) | mBio | Las infecciones por lentivirus persisten en el cerebro pese a la terapia antirretroviral eficaz |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Preclínico (modelo animal) | J Virol | Decaimiento viral rápido en macacos infectados con SIV tratados con terapia antirretroviral cuádruple |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Preclínico (modelo animal) | PLoS One | Terapia antirretroviral supresora combinada con SAHA en macacos rhesus infectados con SIV |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Preclínico (modelo animal) | J Virol Methods | Efecto de HAART oral (AZT, 3TC y lopinavir/ritonavir) sobre linfocitos CD8 en macacos con SHIV 89.6P |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Preclínico (modelo animal) | PLoS Pathog | Régimen antirretroviral muy intensificado logra supresión viral a largo plazo y restringe el reservorio en un modelo de SIDA simio |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Preclínico | Microbes Infect | Nuevo SHIV con proteasa derivada del VIH-1, útil para evaluar inhibidores de proteasa en macacos |
| [12186895](https://pubmed.ncbi.nlm.nih.gov/12186895/) | 2002 | In vitro | J Virol | Procesamiento de la proteína Vif del VIH-1 por la proteasa viral |
| [9875393](https://pubmed.ncbi.nlm.nih.gov/9875393/) | 1998 | In vitro | Antivir Chem Chemother | Actividad antiviral de amplio espectro del derivado de fluoroquinolona K-12, incluidas cepas de VIH-1 resistentes a ritonavir |

---

<!-- review:begin co-lt-20261225-ritonavir-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ritonavir como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | ASISTENCIA Cientifica De Alta Complejidad S.A.S. | 2017-11-23 – 2023-10-31 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |
| [NCT05047601](https://clinicaltrials.gov/study/NCT05047601) | A Study of a Potential Oral Treatment to Prevent COVID-19 in Adults Who Are Exposed to Household Member(s) With a Confirmed Symptomatic COVID-19 Infec… | Phase 2/3 | Completed | 2954 | Clinica de la Costa LTDA. · Caimed S.A.S. · Cireem Sas | 2021-09-09 – 2022-04-12 |
| [NCT04960202](https://clinicaltrials.gov/study/NCT04960202) | EPIC-HR: Study of Oral PF-07321332/Ritonavir Compared With Placebo in Nonhospitalized High Risk Adults With COVID-19 | Phase 2/3 | Completed | 2091 | Fundacion Cardiomet Cequin | 2021-07-16 – 2022-04-25 |
| [NCT05011513](https://clinicaltrials.gov/study/NCT05011513) | Evaluation of Protease Inhibition for COVID-19 in Standard-Risk Patients (EPIC-SR). | Phase 2/3 | Terminated | 1440 | Fundacion Centro de Investigacion Clinica CIC · Centro de Investigacion en Reumatologia y Especialidades Medicas S.A.S, CIREEM S.A.S · Fundacion Cardiomet Cequin | 2021-08-25 – 2022-07-25 |
| [NCT01003990](https://clinicaltrials.gov/study/NCT01003990) | Roll-Over Protocol To Provide Atv And/Or Truvada For Extended Access | Phase 3 | Completed | 710 | Local Institution | 2002-10 – 2016-02 |
| [NCT01384734](https://clinicaltrials.gov/study/NCT01384734) | HIV Attachment Inhibitor to Treat Human Immunodeficiency Virus 1 (HIV-1) Infections | Phase 2 | Completed | 254 | GSK Investigational Site | 2011-07-26 – 2017-05-12 |
| [NCT02386098](https://clinicaltrials.gov/study/NCT02386098) | Strategy-confirming Study of BMS-955176 to Treat HIV-1 Infected Treatment-experienced Adults | Phase 2 | Terminated | 86 | GSK Investigational Site | 2015-07-08 – 2017-06-07 |
| [NCT04390152](https://clinicaltrials.gov/study/NCT04390152) | Safety and Efficacy of Intravenous Wharton's Jelly Derived Mesenchymal Stem Cells in Acute Respiratory Distress Syndrome Due to COVID 19 | Phase 1/2 | Terminated | 6 | Clinical Somer · BioXcellerator | 2020-01-13 – 2022-03-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ritonavir-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19945353 | RITONAX MEM® 100 CAPSULAS | CAPSULA BLANDA | RITONAVIR | Vigente |
| 20066897 | VIRATAZ® TABLETAS | TABLETA RECUBIERTA | ATAZANAVIR+RITONAVIR | Vigente |
| 20109025 | VIRONTAR | COMPRIMIDO | DARUNAVIR + RITONAVIR | Vigente |
| 20109284 | VIRONTAR N COMPRIMIDOS RECUBIERTOS | TABLETA RECUBIERTA | COMBINACIONES (RITONAVIR Y DARUNAVIR) | Vigente |
| 20115574 | LOPINAVIR 200 MG + RITONAVIR 50 MG | TABLETA RECUBIERTA | LOPINAVIR Y RITONAVIR | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ritonavir-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ritonavir los datos contienen 20 registro(s): 15 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 9 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Forma farmacéutica | COMPRIMIDO | 1 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Forma farmacéutica | GRANULOS | 1 |
| Titular del registro | THE LABS S.A.S. | 3 |
| Titular del registro | LABORATORIOS RICHMOND S.A.C.I.F. | 2 |
| Titular del registro | MYLAN LABORATORIES LIMITED | 2 |
| Titular del registro | CIPLA LIMITED | 1 |
| Titular del registro | HETERO LABS LIMITEDUNIT | 1 |
| Titular del registro | AUROBINDO PHARMA LTD | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | RITONAVIR | 4 |
| Descripción ATC | ATAZANAVIR+RITONAVIR | 4 |
| Descripción ATC | DARUNAVIR + RITONAVIR | 2 |
| Descripción ATC | LOPINAVIR Y RITONAVIR | 2 |
| Descripción ATC | otros 3 valor(es) | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ritonavir-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no provienen del prospecto):** síndrome de QT largo (incluida la forma familiar), torsades de pointes, paro cardíaco súbito, enfermedades de la conducción cardíaca, bloqueo auriculoventricular, miocardiopatías, isquemia miocárdica y enfermedad coronaria; pancreatitis, hepatopatía, cirrosis, enfermedad de la vesícula biliar, hiperbilirrubinemia y síndrome de Gilbert; diabetes mellitus, hiperglucemia y cetoacidosis diabética; hipertrigliceridemia y dislipidemias familiares; gota e hiperuricemia; deficiencia de potasio; hepatitis B crónica y hemofilia.
- **Interacciones farmacológicas:** se identificaron 100 interacciones en total. Entre las mostradas, las de nivel **mayor** son loperamida, triamcinolona y budesonida. Entre las de nivel moderado se incluyen corticoides (hidrocortisona, dexametasona, betametasona), antidiabéticos (acarbosa, metformina, alogliptina, canagliflozina, clorpropamida, albiglutida), claritromicina, metronidazol, bupropión, aprepitant, alosetrón y lorcaserina.

<!-- review:begin co-lic-20261105-ritonavir-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cinco registros se encuentran cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ritonavir-1 -->

Consultar el prospecto para advertencias y contraindicaciones oficiales, ya que no se dispuso de ellas.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en estudios preclínicos y in vitro en modelos animales, sin ensayos clínicos, y el SIV no es una indicación terapéutica en humanos. Además, el medicamento figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia) y el perfil de interacciones y contraindicaciones es amplio.

<!-- review:begin co-lic-20261201p-ritonavir-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, el medicamento está comercializado en Colombia con 14 registros sanitarios vigentes y el perfil de interacciones y contraindicaciones es amplio." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201p-ritonavir-1 -->

**Para avanzar se necesita:**
- Definir si existe un uso relevante (por ejemplo, investigación en modelos animales de VIH) o si la predicción debe descartarse como indicación humana.
- Obtener el mecanismo de acción desde DrugBank.
- Descargar y analizar el prospecto de INVIMA para advertencias y contraindicaciones oficiales (brecha de datos bloqueante para el tamizaje de seguridad).
- Aclarar el estado regulatorio.
- Confirmar el papel específico de ritonavir en cada estudio de la literatura, pues varios evalúan regímenes combinados.

<!-- review:begin co-lic-20261105-ritonavir-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar el estado regulatorio, dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ritonavir-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cinco registros se encuentran cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 5 → 14 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Composición de los registros sanitarios corregida: ritonavir solo y en combinación con lopinavir, atazanavir o darunavir | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Composición de los registros sanitarios corregida: ritonavir solo y en combinación con lopinavir, atazanavir o darunavir | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado con 14 registros vigentes“ → figura en los datos del INVIMA; estado en el Resumen rápido y la tabla | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

