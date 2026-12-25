---
layout: default
title: Methylphenidate
parent: Solo Predicción del Modelo (L5)
nav_order: 436
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-23
description: "Methylphenidate: nueva indicación predicha, Síndrome faciodigitogenital (nivel de evidencia L5). Indicación original: METILFENIDATO"
monitor_inn: "methylphenidate"
predicted_indications: ["faciodigitogenital syndrome", "chondromyxoid fibroma", "specific developmental disorder", "dysthymic disorder"]
---

# Methylphenidate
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

## Metilfenidato: De Metilfenidato (indicación registrada sin especificar) a Síndrome Faciodigitogenital
{: .text-alpha }

## Resumen en Una Frase

Metilfenidato es un estimulante del sistema nervioso central registrado en Colombia bajo el nombre de Ritalina y otros productos, cuyo texto de indicación en el registro sanitario solo indica "METILFENIDATO".
El modelo TxGNN predice que podría ser efectivo para **trastorno del desarrollo específico**, con **0 ensayos clínicos** y **18 publicaciones** recuperadas, en su mayoría revisiones y estudios sobre TDAH (una indicación ya establecida del fármaco, no una indicación nueva).
La evidencia es débil: se trata más de una cuestión de clasificación de la enfermedad que de una señal real de reposicionamiento.

> **Nota sobre la selección de la indicación:** Las dos primeras predicciones por puntaje (síndrome faciodigitogenital y fibroma condromixoide) no tienen ensayos ni literatura y carecen de vínculo mecanístico plausible. Este informe se centra en la primera predicción con literatura disponible (trastorno del desarrollo específico) y menciona las demás en la conclusión.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | METILFENIDATO (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Trastorno del desarrollo específico (rank 3; la rank 1 es síndrome faciodigitogenital) |
| Puntaje de Prediccion TxGNN | 0.9999 (0.99988) para trastorno del desarrollo específico; 1.0000 para la predicción rank 1 |
| Nivel de Evidencia | L5 (L5 para las predicciones rank 1 y 2) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decision Recomendada | Hold |

---

## Por que es Razonable esta Prediccion?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Methylphenidate (traducción no oficial): «El clorhidrato de metilfenidato es un estimulante del sistema nervioso central (SNC). Se desconoce el modo de acción terapéutica de METADATE CD en el tratamiento del TDAH en pacientes pediátricos de 6 años de edad o más. El metilfenidato bloquea la recaptación de noradrenalina y dopamina en la neurona presináptica y aumenta la liberación de estas monoaminas al espacio extraneuronal.» Texto original en inglés: "Methylphenidate hydrochloride is a central nervous system (CNS) stimulant. The mode of therapeutic action of METADATE CD in the treatment of ADHD in pediatric patients 6 years of age and older is not known. Methylphenidate blocks the reuptake of norepinephrine and dopamine into the presynaptic neuron and increases the release of these monoamines into the extraneuronal space." ([DailyMed: Metadate Cd (methylphenidate hydrochloride) prescribing information, Lannett Company, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29f06562-6b6a-4ca6-b62e-d08a45fb3dd4), versión del 2026-10-21; consultado el 2026-11-19). Según la información conocida, el metilfenidato bloquea los transportadores de dopamina y noradrenalina, y es un tratamiento de primera línea para el trastorno por déficit de atención e hiperactividad (TDAH). La literatura recuperada respalda este mecanismo, por ejemplo un estudio PET en adultos con TDAH que midió el efecto del metilfenidato de liberación prolongada sobre ambos transportadores (PMID 41128391).

La relación entre la indicación original y la nueva es indirecta. El TDAH es un trastorno del neurodesarrollo, y la etiqueta "trastorno del desarrollo específico" es amplia. Casi todos los artículos recuperados tratan sobre TDAH, que ya es una indicación establecida del metilfenidato. La evidencia sobre trastornos específicos del aprendizaje es solo indirecta (por ejemplo, un estudio de EEG cuantitativo en TDAH con dificultades de aprendizaje, PMID 33012168).

Por ello, esta predicción proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Para las otras dos predicciones de mayor puntaje, no hay vínculo mecanístico respaldado: en el síndrome faciodigitogenital (Aarskog-Scott) el fármaco solo podría, en teoría, aliviar síntomas conductuales tipo TDAH, y en el fibroma condromixoide no existe relevancia conocida.

---

## Evidencia de Ensayos Clinicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se recuperaron 18 publicaciones para esta predicción. Se listan las más relevantes, priorizando estudios clínicos y de cohorte sobre revisiones.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41128391](https://pubmed.ncbi.nlm.nih.gov/41128391/) | 2026 | Estudio de imagen clínica | Psychiatry Clin Neurosci | PET con doble trazador: efecto del metilfenidato de liberación prolongada sobre los transportadores de dopamina y noradrenalina en adultos con TDAH |
| [40527386](https://pubmed.ncbi.nlm.nih.gov/40527386/) | 2025 | Cohorte | Prog Neuropsychopharmacol Biol Psychiatry | Estudio longitudinal de RM: efectos de la exposición acumulada a metilfenidato sobre la estructura cerebral y los síntomas en jóvenes con TDAH |
| [41655471](https://pubmed.ncbi.nlm.nih.gov/41655471/) | 2026 | Cohorte (genética) | Psychiatry Res | Metaanálisis sobre predicción poligénica de la respuesta al tratamiento del TDAH |
| [33012168](https://pubmed.ncbi.nlm.nih.gov/33012168/) | 2021 | Observacional | Clin EEG Neurosci | EEG cuantitativo en TDAH infantil y dificultades de aprendizaje |
| [22449217](https://pubmed.ncbi.nlm.nih.gov/22449217/) | 2012 | Revisión | Expert Rev Neurother | Psicoestimulantes para síntomas tipo TDAH en trastornos del espectro autista |
| [22923783](https://pubmed.ncbi.nlm.nih.gov/22923783/) | 2015 | Revisión | J Atten Disord | Acciones del metilfenidato en cerebro adulto frente a juvenil: eficacia, seguridad y dosis |
| [19627998](https://pubmed.ncbi.nlm.nih.gov/19627998/) | 2009 | Revisión | Neuropharmacology | Neurobiología del TDAH |
| [41057091](https://pubmed.ncbi.nlm.nih.gov/41057091/) | 2025 | Preclínico | Prog Neuropsychopharmacol Biol Psychiatry | Guanfacina oral mejora síntomas tipo TDAH por exposición a manganeso en modelo animal |

Los demás artículos recuperados son revisiones generales, estudios cualitativos o de interacciones con sustancias psicoactivas, sin relación directa con la nueva indicación. No se dispone de ECA para esta indicación.

---

## Informacion de Mercado en Colombia

El medicamento está comercializado; actualmente hay 7 registros sanitarios vigentes.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20204214 | CONSIV®54 MG TABLETAS DE LIBERACION PROLONGADA | TABLETA DE LIBERACION PROLONGADA | METILFENIDATO | Vigente |
| 20233511 | METILFENIDATO 10MG | TABLETA | METILFENIDATO | Vigente |
| 20242636 | ATEXAM® XR 54 | TABLETA DE LIBERACION PROLONGADA | METILFENIDATO | Vigente |
| 20242646 | ATEXAM® XR 18 | TABLETA DE LIBERACION PROLONGADA | METILFENIDATO | Vigente |
| 20242665 | ATEXAM® XR 27 | TABLETA DE LIBERACION PROLONGADA | METILFENIDATO | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-methylphenidate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Methylphenidate los datos contienen 7 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 4 |
| Forma farmacéutica | TABLETA | 2 |
| Titular del registro | EXELTIS S. A.S. | 2 |
| Titular del registro | MONTE VERDE S.A. | 1 |
| Titular del registro | FONDO NACIONAL DE ESTUPEFACIENTES- MINISTERIO DE SALUD Y PROTECCION SOCIAL | 1 |
| Titular del registro | EXELTIS S.A.S. | 1 |
| Titular del registro | NOVARTIS PHARMA AG | 1 |
| Descripción ATC | METILFENIDATO | 6 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-methylphenidate-1 -->

<!-- review:begin co-lt-20261225-methylphenidate-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Methylphenidate como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01259492](https://clinicaltrials.gov/study/NCT01259492) | Efficacy and Safety Study of Methylphenidate Hydrochloride Extended Release in Adults With Childhood-onset Attention Deficit/Hyperactivity Disorder (A… | Phase 3 | Completed | 725 | Novartis Investigative Site | 2010-11 – 2012-08 |
| [NCT01338818](https://clinicaltrials.gov/study/NCT01338818) | Open-label Extension Evaluating Methylphenidate Hydrochloride Extended Release in Adults With Attention Deficit/Hyperactivity Disorder | Phase 3 | Completed | 299 | Novartis Investigative Site | 2011-04 – 2013-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-methylphenidate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento asocia el metilfenidato con contraindicación en:
  - **Cardiovasculares y cerebrovasculares:** hipertensión, enfermedad coronaria, infarto de miocardio, trombosis coronaria, accidente cerebrovascular, infarto cerebral, paro cardíaco súbito, enfermedades de la conducción cardíaca.
  - **Psiquiátricas:** trastorno bipolar, trastorno afectivo mayor, trastornos psicóticos, esquizoafectivo y esquizofreniforme, trastorno mental, abuso o dependencia de sustancias, anorexia nerviosa.
  - **Neurológicas y hematológicas:** epilepsia, trombocitopenia, leucopenia, anemia, hemoglobinopatía.
  - **Otras:** glaucoma, hipertiroidismo, enfermedad de Graves, tirotoxicosis.
- **Interacciones farmacológicas:** se identificaron 137 interacciones. Entre las principales:
  - **Mayor:** bupropión.
  - **Moderadas:** isometepteno, efedrina, epinefrina, polietilenglicol con electrolitos, ácido picosulfúrico, sulfato de sodio.
  - Otras interacciones tienen gravedad no determinada (por ejemplo, metformina, omeprazol, morfina, simvastatina, prednisona).
- Las advertencias y contraindicaciones del prospecto no están disponibles; consultar el prospecto para esa información.

---

## Conclusion y Proximos Pasos

**Decision: Hold**

**Justificación:**
Para trastorno del desarrollo específico no hay ensayos clínicos, y la literatura es indirecta y se centra en TDAH, indicación ya establecida, por lo que no constituye una señal real de reposicionamiento (L4). Las predicciones con mayor puntaje (síndrome faciodigitogenital y fibroma condromixoide) solo tienen respaldo computacional (L5), y la de trastorno distímico (L4) se apoya en evidencia indirecta. Además, existe un perfil amplio de contraindicaciones e interacciones.

<!-- review:begin co-lic-20261105-methylphenidate-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros vigentes en Colombia y existe un perfil amplio de contraindicaciones e interacciones." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methylphenidate-1 -->

**Para avanzar se necesita:**
- Aclarar si "trastorno del desarrollo específico" corresponde a una indicación ya cubierta (TDAH) o a una entidad distinta, para descartar un artefacto de mapeo.
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones (brecha de datos bloqueante para el cribado de seguridad).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la situación regulatoria: confirmar si hay otros productos con metilfenidato vigentes.
- Buscar estudios controlados en la indicación específica antes de reconsiderar la decisión.

<!-- review:begin co-lic-20261105-methylphenidate-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Revisar la situación regulatoria: confirmar por qué los cuatro registros están cancelados y si hay otros productos con metilfenidato vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methylphenidate-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "no hay registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 4 → 7 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metadate Cd (methylphenidate hydrochloride) prescribing information, Lannett Company, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29f06562-6b6a-4ca6-b62e-d08a45fb3dd4) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

