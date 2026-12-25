---
layout: default
title: Naproxen
parent: Solo Predicción del Modelo (L5)
nav_order: 461
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Naproxen: nueva indicación predicha, Síndrome de braquidactilia-sindactilia (nivel de evidencia L5). Indicación original: Combinaciones de tiocolchicósido"
monitor_inn: "Naproxen"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
---

# Naproxen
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

## Naproxeno: De Combinaciones con Tiocolchicósido/Naproxeno a Síndrome de Braquidactilia-Sindactilia
{: .text-alpha }

## Resumen en Una Frase

Naproxeno es un antiinflamatorio no esteroideo (AINE) que en Colombia se registró bajo licencias de naproxeno solo y de productos asociados con tiocolchicósido.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de braquidactilia-sindactilia**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción.

<!-- review:begin co-lic-20261105-naproxen-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Naproxeno es un antiinflamatorio no esteroideo (AINE) que en Colombia se registró bajo licencias de naproxeno solo y de productos asociados con tiocolchicósido, todas ellas hoy canceladas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-naproxen-2 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Combinaciones de tiocolchicósido |
| Nueva Indicación Predicha | Síndrome de braquidactilia-sindactilia |
| Puntaje de Predicción TxGNN | 0.9935 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Naproxen (traducción no oficial): «El naproxeno tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción de NAPRELAN, al igual que el de otros AINE, no se comprende por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of NAPRELAN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893), versión del 2026-01-08; consultado el 2026-11-19). Por conocimiento general, el naproxeno es un inhibidor no selectivo de las ciclooxigenasas COX-1 y COX-2 (PTGS1 y PTGS2), lo que reduce la síntesis de prostaglandinas. Su uso clínico conocido incluye artritis reumatoide, artrosis, espondilitis anquilosante, tendinitis, bursitis, gota aguda y dismenorrea primaria.

El síndrome de braquidactilia-sindactilia es una malformación congénita rara de las extremidades, de origen genético y del desarrollo. No se ha identificado una vía plausible que conecte la inhibición de prostaglandinas con su causa subyacente. En el mejor de los casos, un beneficio sería sintomático (dolor o inflamación) y no modificaría la enfermedad.

El puntaje alto (0.9935) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un mecanismo validado. Debe tratarse como una hipótesis por contrastar, no como un hallazgo accionable. Las otras tres predicciones principales (síndrome de microftalmia colobomatosa-displasia rizomélica, displasia acromesomélica tipo Hunter-Thompson y síndrome de braquiolmia-amelogénesis imperfecta) son igualmente enfermedades genéticas raras, con puntajes de 0.9922, 0.9917 y 0.9906, también sin evidencia de respaldo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lt-20261225-naproxen-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Naproxen como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00346216](https://clinicaltrials.gov/study/NCT00346216) | Prospective Randomized Evaluation Of Celecoxib Integrated Safety Vs Ibuprofen Or Naproxen | Phase 4 | Completed | 24081 | Hospital Pablo Tobon Uribe - Unidad de Investigaciones · Reumalab S.A.S. · IPS Rodrigo Botero S.A.S. y 4 centro(s) más | 2006-10-04 – 2016-04-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-naproxen-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 17145 | NAPROXENO250 MG COMPRIMIDOS | TABLETA | NAPROXENO | Vigente |
| 19904176 | NAPROXENO SODICO 550 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | NAPROXENO | Vigente |
| 19915081 | LUMBAL® TABLETA RECUBIERTA | TABLETA RECUBIERTA | CAFEINA | Vigente |
| 19929252 | NAPROXENO 500 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | NAPROXENO | Vigente |
| 19939580 | NAPROXENO 125 MG/5ML POLVO PARA SUSPENSION | POLVO PARA RECONSTITUIR A SOLUCION ORAL | NAPROXENO | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-naproxen-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Naproxen los datos contienen 20 registro(s): 17 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 6 |
| Forma farmacéutica | TABLETA RECUBIERTA | 5 |
| Forma farmacéutica | CAPSULA DURA | 2 |
| Forma farmacéutica | POLVO PARA RECONSTITUIR A SOLUCION ORAL | 1 |
| Forma farmacéutica | SUSPENSION ORAL | 1 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | AMERICAN GENERICS S.A.S. | 2 |
| Titular del registro | PENTACOOP S.A. | 2 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 2 |
| Titular del registro | GENFAR S.A. | 1 |
| Titular del registro | LAFRANCOL INTERNACIONAL S.A.S. | 1 |
| Titular del registro | otros 7 valor(es) | 7 |
| Descripción ATC | NAPROXENO | 15 |
| Descripción ATC | CAFEINA | 1 |
| Descripción ATC | PARACETAMOL. COMBINACIONES CON PSICOLECTICOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-naproxen-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no provienen del prospecto):** hipertensión, insuficiencia hepática y enfermedad hepática, enfermedad renal, insuficiencia cardíaca congestiva, enfermedad coronaria y aterosclerosis coronaria, infarto de miocardio y trombosis coronaria, accidente cerebrovascular y enfermedad cerebrovascular, infarto cerebral, trastornos de la coagulación, anemia (incluida la macrocítica) y hemoglobinopatías, epilepsia, diabetes mellitus y cetoacidosis diabética, osteoporosis (incluida la posmenopáusica), obesidad, hiperplasia prostática benigna, enfermedad de la vesícula biliar, piouréter y abuso/dependencia de sustancias.
- **Interacciones farmacológicas:** los datos compilados solo registran la farmacología sobre sus dianas humanas, COX-1 (PTGS1) y COX-2 (PTGS2); no hay interacciones con otros fármacos con nivel de gravedad definido.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible entre la inhibición de COX y una malformación congénita de origen genético.

<!-- review:begin co-lic-20261105-naproxen-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible entre la inhibición de COX y una malformación congénita de origen genético. Además, todos los registros sanitarios del naproxeno en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-naproxen-3 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Revisión de literatura que explore un vínculo biológico entre la vía de prostaglandinas y el síndrome
- Prospecto oficial de INVIMA con advertencias y contraindicaciones, para el análisis de seguridad
- Considerar priorizar otras indicaciones con mayor plausibilidad biológica

<!-- review:begin co-lic-20261031-naproxen-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria (registros cancelados) y la compatibilidad de vías de administración / Considerar priorizar otras indicaciones con mayor plausibilidad biológica" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-naproxen-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registros cancelados) y la compatibilidad de vías de administración" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "todas ellas hoy canceladas" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, todos los registros sanitarios del naproxeno en Colombia están cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

