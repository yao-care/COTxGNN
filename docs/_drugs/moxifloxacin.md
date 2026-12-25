---
layout: default
title: Moxifloxacin
parent: Solo Predicción del Modelo (L5)
nav_order: 457
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Moxifloxacin: nueva indicación predicha, Síndrome de hiperviscosidad policlonal (nivel de evidencia L5). Indicación original: Dexametasona y antiinfecciosos"
monitor_inn: "moxifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
---

# Moxifloxacin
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

## Moxifloxacino: De Dexametasona y Antiinfecciosos (Moxifloxacina) a Síndrome de Hiperviscosidad Policlonal
{: .text-alpha }

## Resumen en Una Frase

Moxifloxacino es un antibiótico fluoroquinolónico, registrado en Colombia en una solución oftálmica combinada con dexametasona y en tabletas recubiertas de 400 mg.
El modelo TxGNN predice que podría ser efectivo para **síndrome de hiperviscosidad policlonal**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta indicación; se trata únicamente de una predicción del modelo TxGNN (aprendizaje profundo).
Entre las demás predicciones, solo la **peste bubónica** muestra evidencia preclínica plausible (estudios in vitro y en animales).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dexametasona y antiinfecciosos (registro de la solución oftálmica); moxifloxacina (tabletas) |
| Nueva Indicación Predicha | Síndrome de hiperviscosidad policlonal |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 15 de 19) |
| Número de Registros Sanitarios | 19 (vigentes: 15) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Moxifloxacin (traducción no oficial): «Moxifloxacino Tableta es un miembro de la clase de agentes antibacterianos de las fluoroquinolonas. […] La acción bactericida del moxifloxacino resulta de la inhibición de la topoisomerasa II (DNA girasa) y de la topoisomerasa IV, necesarias para la replicación, la transcripción, la reparación y la recombinación del DNA bacteriano.» Texto original en inglés: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), versión del 2026-11-06; consultado el 2026-11-19). Según la información conocida, moxifloxacino es una fluoroquinolona antibacteriana que inhibe la ADN girasa y la topoisomerasa IV bacterianas. Su eficacia está establecida en infecciones bacterianas, no en trastornos de la viscosidad sanguínea.

La hiperviscosidad policlonal surge por un aumento de las inmunoglobulinas séricas. No se identifica un vínculo mecanístico plausible con un antibacteriano; el puntaje alto del modelo TxGNN (aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Otras indicaciones hematológicas predichas por el modelo (gammapatía monoclonal, trastornos hematológicos congénitos) solo tienen relación indirecta, como prevención o tratamiento de infecciones en pacientes con neutropenia o trasplante.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para síndrome de hiperviscosidad policlonal.

*Nota: para otras indicaciones predichas existen ensayos solo indirectamente relacionados (por ejemplo, [NCT00324324](https://clinicaltrials.gov/study/NCT00324324), Fase 3, terminado, 240 participantes, profilaxis antibacteriana tras trasplante alogénico de progenitores hematopoyéticos; y [NCT00062231](https://clinicaltrials.gov/study/NCT00062231), terminado, 351 participantes, terapia oral empírica de la fiebre en pacientes oncológicos neutropénicos). Ninguno evalúa la indicación principal.*

---

## Informacion de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19902058 | AVELOX®400 MG COMPRIMIDOS | TABLETA RECUBIERTA | MOXIFLOXACINA | Vigente |
| 19924029 | AVELOX® IV SOLUCIÓN PARA INFUSIÓN 400 MG/250 ML | SOLUCION INYECTABLE | MOXIFLOXACINA | Vigente |
| 19941675 | VIGAMOX® SOLUCION OFTALMICA ESTERIL | SOLUCION OFTALMICA | MOXIFLOXACINO | Vigente |
| 19950731 | QUINOMAX® 400 MG TABLETA CUBIERTA | TABLETA CUBIERTA CON PELICULA | MOXIFLOXACINA | Vigente |
| 19997612 | VIGADEXA® SOLUCIÓN OFTÁLMICA ESTÉRIL | SOLUCION OFTALMICA | DEXAMETASONA Y ANTIINFECCIOSOS | Vigente |

Se muestran 5 de 19 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-moxifloxacin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Moxifloxacin los datos contienen 19 registro(s): 15 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OFTALMICA | 7 |
| Forma farmacéutica | TABLETA RECUBIERTA | 5 |
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 3 |
| Titular del registro | BAYER A.G. | 2 |
| Titular del registro | NOVARTIS PHARMA AG | 2 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | MOXIFLOXACINA | 8 |
| Descripción ATC | MOXIFLOXACINO | 4 |
| Descripción ATC | DEXAMETASONA Y ANTIINFECCIOSOS | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-moxifloxacin-1 -->

<!-- review:begin co-lt-20261225-moxifloxacin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Moxifloxacin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00656747](https://clinicaltrials.gov/study/NCT00656747) | Moxifloxacin Versus Amoxicillin Clavulanic Acid in Treatment of Acute Exacerbation of Chronic Bronchitis | Phase 4 | Completed | 1372 | Cali · Bogotá · Bucaramanga y 1 centro(s) más | 2008-03 – 2010-12 |
| [NCT00805558](https://clinicaltrials.gov/study/NCT00805558) | Comparison of Moxifloxacin With Ciprofloxacin/Metronidazole on Patients With Chronic Periodontitis | Phase 4 | Completed | 76 | Faculta Nacional de Salud Publica Universidad de Antioquia | 2009-02 – 2010-04 |
| [NCT02125812](https://clinicaltrials.gov/study/NCT02125812) | Adjunctive Systemic Administration of Moxifloxacin in the Treatment of Aggressive Periodontitis | Phase 4 | Completed | 40 | Faculty of Dentistry | 2011-08 – 2014-04 |
| [NCT02839421](https://clinicaltrials.gov/study/NCT02839421) | Efficacy of Three Antibiotic Protocols for Aggressive Periodontitis Treatment | Phase 4 | Unknown | 36 | Faculty of Dentistry | 2015-12 – 2019-05-31 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |
| [NCT01968733](https://clinicaltrials.gov/study/NCT01968733) | Efficacy and Safety Study of Intravenous to Oral Solithromycin (CEM-101) Compared to Intravenous to Oral Moxifloxacin in Treatment of Patients With Co… | Phase 3 | Completed | 863 | Medellín · Cali | 2013-11 – 2015-09 |
| [NCT02679573](https://clinicaltrials.gov/study/NCT02679573) | Study to Compare Delafloxacin to Moxifloxacin for the Treatment of Adults With Community-acquired Bacterial Pneumonia | Phase 3 | Completed | 860 | Melinta 306 Study Site | 2016-12-14 – 2018-08-07 |
| [NCT00431678](https://clinicaltrials.gov/study/NCT00431678) | Efficacy and Safety of Sequential IV/PO Moxifloxacin in Comparison to IV Levofloxacin Plus IV Ceftriaxone Followed by PO Levofloxacin, in the Treatmen… | Phase 3 | Completed | 738 | Bogotá · Bucaramanga | 2004-01 – 2005-07 |
| [NCT01198626](https://clinicaltrials.gov/study/NCT01198626) | Efficacy and Safety Study of JNJ-32729463 Compared With Moxifloxacin for the Treatment of Subjects Requiring Hospitalization for Community-Acquired Ba… | Phase 2 | Terminated | 32 | Furiex Research Site | 2010-10 – 2011-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-moxifloxacin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo (según el grafo de conocimiento, no según el prospecto):** síndrome de QT largo (incluido el familiar), torsades de pointes, paro cardíaco súbito, enfermedades de la conducción cardíaca, isquemia miocárdica y enfermedad coronaria; epilepsia; miastenia gravis y enfermedades de la unión neuromuscular; neuropatía periférica y enfermedades del sistema nervioso periférico; tendinitis, periartritis y exostosis; cirrosis hepática y lesión hepática inducida por fármacos; deficiencia de potasio; colitis por *Clostridium difficile* y enterocolitis necrosante perinatal.
- **Interacciones farmacológicas:** se identificaron 336 interacciones. Entre las de nivel **mayor** figuran corticoesteroides (hidrocortisona, triamcinolona, dexametasona, betametasona), bupropión y clorpropamida. Entre las de nivel moderado: antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, canagliflozina, albiglutida), famotidina, loperamida, ácido acetilsalicílico, balsalazida, bisacodilo y sales de calcio y potasio.
- **Aviso relevante:** la predicción para "enfermedad hematológica asociada a neuropatía periférica adquirida" plantea una preocupación de seguridad, pues las fluoroquinolonas se asocian con neuropatía periférica.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para síndrome de hiperviscosidad policlonal es solo un resultado del modelo (L5), sin ensayos ni literatura, y sin mecanismo plausible. Además, el perfil de seguridad del fármaco es considerable.

<!-- review:begin co-lic-20261125b-moxifloxacin-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Además, no existen registros sanitarios vigentes en Colombia y el perfil" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-moxifloxacin-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto del INVIMA para completar advertencias y contraindicaciones oficiales (brecha bloqueante).
- Obtener datos del mecanismo de acción desde DrugBank.
- Reorientar el análisis hacia la **peste bubónica**, la única indicación con respaldo preclínico plausible (L4), evaluando si hay interés clínico y regulatorio local.

<!-- review:begin co-lic-20261031-moxifloxacin-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Reorientar el análisis hacia la **peste bubónica**, la única indicación con respaldo preclínico plausible (L4), evaluando si hay interés clínico y regulatorio local. / Confirmar la situación regulatoria (registros cancelados) antes de cualquier desarrollo en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-moxifloxacin-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Confirmar la situación regulatoria (registros cancelados) antes de cualquier desarrollo en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-11-25 | Eliminado: «Además, no existen registros sanitarios vigentes en Colombia y el…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

