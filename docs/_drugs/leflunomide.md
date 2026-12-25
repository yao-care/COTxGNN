---
layout: default
title: Leflunomide
parent: Solo Predicción del Modelo (L5)
nav_order: 386
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Leflunomide: nueva indicación predicha, Síndrome de braquidactilia-sindactilia (nivel de evidencia L5). Indicación original: Leflunomida"
monitor_inn: "Leflunomide"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Leflunomide
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Leflunomida: De Leflunomida (indicación no detallada en el registro) a Síndrome de Braquidactilia-Sindactilia
{: .text-alpha }

## Resumen en Una Frase

Leflunomida es un fármaco oral inmunomodulador que se ha utilizado en artritis reumatoide activa y en la prevención del rechazo de trasplantes; en los registros sanitarios colombianos, sin embargo, solo figura el nombre del principio activo como indicación.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de braquidactilia-sindactilia**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.
La predicción se basa únicamente en el modelo, y existen argumentos biológicos que la contradicen.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Leflunomida (el registro no detalla la indicación; en la literatura farmacológica: artritis reumatoide activa) |
| Nueva Indicación Predicha | Síndrome de braquidactilia-sindactilia |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Leflunomide (traducción no oficial): «La leflunomida es un agente inmunomodulador isoxazólico que inhibe la dihidroorotato deshidrogenasa (una enzima mitocondrial que participa en la síntesis de novo de pirimidinas) y tiene actividad antiproliferativa. Varios modelos experimentales in vivo e in vitro han demostrado un efecto antiinflamatorio.» Texto original en inglés: "Leflunomide is an isoxazole immunomodulatory agent that inhibits dihydroorotate dehydrogenase (a mitochondrial enzyme involved in de novo pyrimidine synthesis) and has antiproliferative activity. Several in vivo and in vitro experimental models have demonstrated an anti-inflammatory effect." ([DailyMed: Arava (leflunomide) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=320f63f2-fac3-4aee-aff8-85724e00ef52), versión del 2025-06-04; consultado el 2026-11-19). Según el conocimiento farmacológico general, la leflunomida (a través de su metabolito activo, la teriflunomida) inhibe la enzima dihidroorotato deshidrogenasa (DHODH). Esto reduce la síntesis de pirimidinas y frena la proliferación de linfocitos activados, lo que explica su uso en enfermedades autoinmunes.

El síndrome de braquidactilia-sindactilia es una malformación congénita de las extremidades, de origen genético y del desarrollo, que no depende de la proliferación linfocitaria. Por ello, **no se identifica un vínculo mecanístico validado** entre la indicación original y la nueva. El puntaje alto de TxGNN (0.9993) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Además, hay señales en sentido contrario: la inhibición de DHODH se asocia con malformaciones de las extremidades (por ejemplo, el síndrome de Miller, causado por pérdida de función de DHODH), y la leflunomida es un teratógeno conocido. Esto sugiere un riesgo más que un beneficio terapéutico en un trastorno del desarrollo de las extremidades.

La segunda predicción del modelo, el síndrome de microftalmia colobomatosa-displasia rizomélica (puntaje 0.9993), presenta la misma situación: es un trastorno congénito raro, sin vínculo mecanístico establecido, sin evidencia clínica y con los mismos motivos de preocupación por teratogenicidad.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-leflunomide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Todos los registros sanitarios de leflunomida en Colombia están cancelados; actualmente no hay productos vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-leflunomide-1 -->

---

<!-- review:begin co-lt-20261225-leflunomide-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Leflunomide como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01709578](https://clinicaltrials.gov/study/NCT01709578) | To Evaluate The Effect Of SAR153191 (REGN88) Added To Other RA Drugs In Patients With RA Who Are Not Responding To Or Intolerant Of Anti-TNF Therapy (… | Phase 3 | Completed | 546 | Investigational Site Number 170001 · Investigational Site Number 170006 · Investigational Site Number 170012 y 4 centro(s) más | 2012-10 – 2015-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-leflunomide-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19963298 | INFLAXEN 20 MG | CAPSULA BLANDA | LEFLUNOMIDE | Vigente |
| 20127508 | ZORATOMIN® 20 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | LEFLUNOMIDE | Vigente |
| 20152814 | LEFLUNOMIDA 20 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | LEFLUNOMIDE | Vigente |
| 230658 | ARAVA® TABLETAS RECUBIERTAS 20 MG. | TABLETA RECUBIERTA | LEFLUNOMIDE | Vigente |
| 20103196 | LERADA® 20MG | TABLETA CUBIERTA CON PELICULA | LEFLUNOMIDE | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-leflunomide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Leflunomide los datos contienen 7 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 3 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | PROCAPS S.A. | 1 |
| Titular del registro | HB HUMAN BIOSCIENCE S.A.S. | 1 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S. | 1 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 1 |
| Titular del registro | ALTADIS FARMACEUTICA S.A.S. | 1 |
| Descripción ATC | LEFLUNOMIDE | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-leflunomide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento asocia la leflunomida con contraindicación en las siguientes condiciones:
  - Hepáticas: insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, infección crónica por virus de la hepatitis B y C.
  - Renales: enfermedad renal, piouréter.
  - Hematológicas: trombocitopenia, neutropenia (incluidas diversas formas congénitas, como el síndrome de Kostmann y la neutropenia idiopática del adulto), agranulocitosis, pancitopenia, anemia (incluida la macrocítica), neutropenia cíclica.
  - Neurológicas: enfermedad del sistema nervioso periférico, neuropatía periférica.
  - Pulmonares e infecciosas: enfermedad pulmonar intersticial, neumocistosis, aspergilosis.
- **Interacciones Farmacológicas**: solo se registra la interacción farmacológica con su diana, la dihidroorotato deshidrogenasa (DHODH, quinona), que corresponde al mecanismo de acción y no a una interacción clínica con otros fármacos.
- **Teratogenicidad**: la leflunomida es un teratógeno conocido, lo cual es especialmente relevante para un trastorno del desarrollo como el propuesto.

No se dispone de las advertencias y contraindicaciones del prospecto del INVIMA; consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es solo del modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico validado. Además, la teratogenicidad conocida de la leflunomida y la relación de DHODH con malformaciones de las extremidades argumentan en contra de un beneficio terapéutico.

<!-- review:begin co-lic-20261105-leflunomide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, la teratogenicidad conocida de la leflunomida y la relación de DHODH con malformaciones de las extremidades argumentan en contra de un beneficio terapéutico. Los registros sanitarios en Colombia están todos cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-leflunomide-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank.
- Prospecto del INVIMA con advertencias y contraindicaciones para completar la evaluación de seguridad.
- Evidencia biológica o preclínica que justifique un vínculo entre la inhibición de DHODH y el síndrome de braquidactilia-sindactilia.
- Revisión de la plausibilidad de la predicción por expertos, dada la señal de teratogenicidad.
- Aclaración del estado regulatorio.

<!-- review:begin co-lic-20261105-leflunomide-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclaración del estado regulatorio, ya que no hay productos vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-leflunomide-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Todos los registros sanitarios de leflunomida en Colombia están cancelados; actualmente no hay productos vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Los registros sanitarios en Colombia están todos cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que no hay productos vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Arava (leflunomide) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=320f63f2-fac3-4aee-aff8-85724e00ef52) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

