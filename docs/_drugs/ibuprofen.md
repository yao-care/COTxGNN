---
layout: default
title: Ibuprofen
parent: Solo Predicción del Modelo (L5)
nav_order: 333
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Ibuprofen: nueva indicación predicha, Displasia acromesomélica, tipo Hunter-Thompson (nivel de evidencia L5). Indicación original: Ibuprofeno"
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Ibuprofen
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Ibuprofeno: De Ibuprofeno (indicación no detallada) a Displasia acromesomélica, tipo Hunter-Thompson
{: .text-alpha }

## Resumen en Una Frase

Ibuprofeno es un antiinflamatorio no esteroideo (AINE) ampliamente utilizado por sus efectos analgésico y antipirético; en Colombia tiene registros sanitarios en varias formas farmacéuticas (orales, tópicas e inyectables).
El modelo TxGNN predice que podría ser efectivo para **displasia acromesomélica tipo Hunter-Thompson**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: es una predicción puramente computacional.

<!-- review:begin co-lic-20261125-ibuprofen-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "en Colombia su único registro sanitario corresponde a una suspensión oral pediátrica." Corregido según los datos del INVIMA: ibuprofeno tiene muchos registros sanitarios en formas orales, tópicas e inyectables. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-ibuprofen-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ibuprofeno (el registro no detalla la indicación; uso conocido: analgésico y antipirético) |
| Nueva Indicación Predicha | Displasia acromesomélica, tipo Hunter-Thompson |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ibuprofen (traducción no oficial): «El ibuprofeno tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción de CALDOLOR, al igual que el de otros AINE, no se conoce por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684), versión del 2026-01-29; consultado el 2026-11-19). Según la información conocida, el ibuprofeno es un inhibidor no selectivo de la ciclooxigenasa (COX-1 y COX-2), y su eficacia como analgésico y antipirético está bien establecida.

La displasia acromesomélica tipo Hunter-Thompson es un trastorno esquelético causado por variantes de pérdida de función en el gen *CDMP1/GDF5*, que alteran la señalización de BMP. No se identifica un mecanismo plausible que conecte la inhibición de COX con la corrección de ese defecto.

El puntaje alto (0.9974) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como las displasias esqueléticas raras, y no una relación biológica demostrada. En el mejor de los casos, el ibuprofeno podría servir como manejo sintomático del dolor, lo cual sería cuidado de soporte y no reposicionamiento.

Otras predicciones del modelo (todas L5, sin evidencia y con recomendación Hold) incluyen: síndrome de braquiolmia-amelogénesis imperfecta, miosclerosis, braquiolmia, síndrome de braquidactilia-sindactilia, pseudoacondroplasia y síndrome de microftalmía colobomatosa-displasia rizomélica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-ibuprofen-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ibuprofen como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00346216](https://clinicaltrials.gov/study/NCT00346216) | Prospective Randomized Evaluation Of Celecoxib Integrated Safety Vs Ibuprofen Or Naproxen | Phase 4 | Completed | 24081 | Hospital Pablo Tobon Uribe - Unidad de Investigaciones · Reumalab S.A.S. · IPS Rodrigo Botero S.A.S. y 4 centro(s) más | 2006-10-04 – 2016-04-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ibuprofen-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1985022 | IBUPROFENO SUSPENSION | SUSPENSION ORAL | IBUPROFENO | Vigente |
| 19908253 | METOCARBAMOL 500 MG + IBUPROFENO 200 MG TABLETAS RECUBIERTAS | TABLETA CUBIERTA CON PELICULA | IBUPROFEN COMBINACIONES | Vigente |
| 19908637 | DIFAST FTABLETAS | TABLETA RECUBIERTA | IBUPROFEN COMBINACIONES | Vigente |
| 19914680 | IBUPROFENO 800 MG | TABLETA CUBIERTA CON PELICULA | IBUPROFENO | Vigente |
| 19927727 | IBUPROFENO SUSPENSION | SUSPENSION ORAL | IBUPROFENO | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ibuprofen-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ibuprofen los datos contienen 20 registro(s): 19 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION ORAL | 5 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 3 |
| Forma farmacéutica | TABLETA RECUBIERTA | 3 |
| Forma farmacéutica | CAPSULA BLANDA | 3 |
| Forma farmacéutica | CAPSULA DURA | 2 |
| Forma farmacéutica | GEL TOPICO | 1 |
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | COMPRIMIDO | 1 |
| Titular del registro | GENFAR S.A. | 2 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 2 |
| Titular del registro | COOPERATIVA NACIONAL DE DROGUISTAS DETALLISTAS - COOPIDROGAS | 2 |
| Titular del registro | AMERICAN GENERICS S.A.S. | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | otros 10 valor(es) | 10 |
| Descripción ATC | IBUPROFENO | 14 |
| Descripción ATC | IBUPROFEN COMBINACIONES | 4 |
| Descripción ATC | BUTILESCOPOLAMINA Y ANALGESICOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ibuprofen-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen de un prospecto):** el modelo asocia el ibuprofeno con posibles contraindicaciones en hipertensión, insuficiencia hepática, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, enfermedad ulcerosa péptica, enfermedad inflamatoria intestinal, lupus eritematoso sistémico, trastornos de la coagulación, accidente cerebrovascular, infarto cerebral e infarto de miocardio, entre otras (epilepsia, EPOC, hipotiroidismo, diabetes, cetoacidosis diabética, hiperplasia prostática benigna, hipotensión, deficiencia de potasio y abuso de sustancias).
- **Interacciones y dianas farmacológicas:** se identificaron 6 dianas: COX-1 (PTGS1), COX-2 (PTGS2), PPAR-γ, ASIC1, SMCT1 (SLC5A8) y el transportador de aminoácidos acoplado a protones 1 (SLC36A1). No hay niveles de severidad de interacción con otros fármacos.
- **Consideración adicional:** la exposición prenatal a AINE plantea preocupaciones de seguridad, lo que desfavorece su uso en malformaciones congénitas del desarrollo.

Consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es solo computacional (L5), sin ensayos ni publicaciones, y no existe un vínculo mecanístico plausible entre la inhibición de COX y la señalización GDF5/BMP.

<!-- review:begin co-lic-20261105-ibuprofen-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción es solo computacional (L5), sin ensayos ni publicaciones, y no existe un vínculo mecanístico plausible entre la inhibición de COX y la señalización GDF5/BMP. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ibuprofen-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto aprobado (advertencias y contraindicaciones) para completar el análisis de seguridad
- Estudios preclínicos que demuestren un vínculo biológico entre la inhibición de COX y la patogenia de la enfermedad
- Verificar la situación regulatoria actual del ibuprofeno en Colombia (registros vigentes de otros productos)
- Evaluación de la ruta de administración y de la población objetivo (pediátrica, con posible riesgo en etapas del desarrollo)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-11-25 | «su único registro sanitario corresponde a una suspensión oral pediátri…» → «tiene registros sanitarios en varias formas farmacéuticas (orales, tóp…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

