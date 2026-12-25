---
layout: default
title: Diclofenac
parent: Solo Predicción del Modelo (L5)
nav_order: 219
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Diclofenac: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (según la predicción de mayor puntaje… (nivel de evidencia L5). Indicación original: Tramadol y diclofenaco (combinación analgésica)"
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
---

# Diclofenac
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

## Diclofenaco: De Tramadol y Diclofenaco a Hipotricosis simple del cuero cabelludo
{: .text-alpha }

## Resumen en Una Frase

Diclofenaco es un antiinflamatorio no esteroideo (AINE).
El modelo TxGNN predice que podría ser efectivo para **artritis idiopática juvenil**, con **0 ensayos clínicos** y **14 publicaciones** (en su mayoría estudios pequeños, antiguos y de baja calidad) que respaldan de forma limitada esta dirección.

<!-- review:begin co-lic-20261105-diclofenac-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Diclofenaco es un antiinflamatorio no esteroideo (AINE) que, en Colombia, estuvo registrado en una combinación con tramadol (producto DICASEN® 50/50)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-diclofenac-3 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tramadol y diclofenaco (combinación analgésica) |
| Nueva Indicación Predicha | Artritis idiopática juvenil (según la predicción de mayor puntaje, "hipotricosis simple del cuero cabelludo", no existe respaldo clínico; se destaca la artritis idiopática juvenil por ser la primera predicción con evidencia) |
| Puntaje de Predicción TxGNN | 0.9969 (hipotricosis simple del cuero cabelludo) |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

> Nota: la predicción de mayor puntaje (hipotricosis simple del cuero cabelludo, 0.9969) solo tiene respaldo del modelo (nivel L5, sin ensayos ni publicaciones). Este informe se centra en la artritis idiopática juvenil, la primera predicción con literatura disponible. Las demás predicciones del top 10 son solo predicciones del modelo, sin evidencia real, y se mantienen en "Hold".

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Diclofenac (traducción no oficial): «El diclofenaco tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción del diclofenaco, al igual que el de otros AINE, no se comprende por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970), versión del 2026-09-24; consultado el 2026-11-19). Según lo conocido, el diclofenaco es un inhibidor no selectivo de COX-1 y COX-2, que reduce la inflamación y el dolor mediada por prostaglandinas. Los datos farmacológicos compilados también lo asocian con otros blancos (TRPM3, PPARG, ASIC3 y el transportador SLC36A1).

La indicación original (analgesia con tramadol + diclofenaco) y la artritis idiopática juvenil comparten un componente de dolor e inflamación articular, que es precisamente donde actúan los AINE. Por eso el ajuste mecanístico para el control sintomático es directo y plausible.

Sin embargo, esto no es un reposicionamiento realmente novedoso: el diclofenaco ya forma parte de la práctica histórica con AINE en artritis juvenil. No modifica el curso de la enfermedad, y la atención moderna se basa en FAME y biológicos. Para el resto de las predicciones (enfermedades genéticas esqueléticas, alopecias, síndrome WHIM, etc.), no se identifica un vínculo mecanístico plausible en los datos disponibles.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3052965](https://pubmed.ncbi.nlm.nih.gov/3052965/) | 1988 | Estudio cruzado | Clin Exp Rheumatol | Comparación simple ciego de naproxeno, diclofenaco y tolmetina en 28 niños con artritis crónica juvenil seronegativa durante 12 semanas |
| [6361986](https://pubmed.ncbi.nlm.nih.gov/6361986/) | 1983 | Estudio clínico | Scand J Rheumatol | Tratamiento de artritis reumatoide juvenil con diclofenaco; farmacocinética en niños de 2 a 7 años |
| [2235663](https://pubmed.ncbi.nlm.nih.gov/2235663/) | 1990 | Estudio clínico abierto | Pediatr Med Chir | Eficacia del diclofenaco sódico en 26 pacientes de 2 a 16 años con poliartritis juvenil crónica |
| [10756785](https://pubmed.ncbi.nlm.nih.gov/10756785/) | 1997 | Estudio comparativo | Rev Med Chir Soc Med Nat Iasi | Comparación de diclofenaco, paduden y aspirina en 100 niños con artritis crónica juvenil |
| [723822](https://pubmed.ncbi.nlm.nih.gov/723822/) | 1978 | Estudio clínico | Minerva Pediatr | Diclofenaco sódico en artritis reumatoide infantil (sin resumen disponible) |
| [8422565](https://pubmed.ncbi.nlm.nih.gov/8422565/) | 1993 | Revisión | Br J Rheumatol | Uso de AINE en enfermedades reumáticas pediátricas; diclofenaco, ibuprofeno, tolmetina y naproxeno tienen eficacia y tolerancia similares |
| [1884567](https://pubmed.ncbi.nlm.nih.gov/1884567/) | 1991 | Revisión | Clin Pharmacokinet | Farmacocinética clínica de fármacos usados en artritis juvenil |
| [11735667](https://pubmed.ncbi.nlm.nih.gov/11735667/) | 2001 | Revisión | Paediatr Drugs | Riesgos y beneficios de los AINE en niños comparados con paracetamol |
| [17474954](https://pubmed.ncbi.nlm.nih.gov/17474954/) | 2007 | Encuesta | Paediatr Anaesth | Uso de AINE en lactantes; el diclofenaco está autorizado en mayores de 1 año para artritis reumatoide juvenil |
| [37144854](https://pubmed.ncbi.nlm.nih.gov/37144854/) | 2023 | Serie de casos | Pediatr Pulmonol | AIJ con hemorragia alveolar difusa al inicio (no específico del fármaco) |

---

<!-- review:begin co-lt-20261225-diclofenac-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Diclofenac como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT00649610](https://clinicaltrials.gov/study/NCT00649610) | Randomized, Double Blind, Multicenter Study of the Safety and Efficacy of Valdecoxib 40 mg Once Daily Compared With Diclofenac 75 mg Twice Daily in Ac… | Phase 4 | Completed | 340 | Pfizer Investigational Site | 2002-11 – 2003-05 |
| [NCT00671320](https://clinicaltrials.gov/study/NCT00671320) | A Multi-Center, Randomized, Double-Blind, Parallel Group Study To Compare The Efficacy And Tolerability Of Valdecoxib And Diclofenac In Patients With… | Phase 4 | Completed | 202 | Pfizer Investigational Site | 2002-12 – 2003-10 |
| [NCT06857110](https://clinicaltrials.gov/study/NCT06857110) | "Supracondylar Radial Nerve Block Guided by Ultrasound Versus Hematoma Block for Analgesic Management in Closed Reduction of Distal Radius Fractures" | N/A | Recruiting | 50 | Hospital Universitario San Ignacio | 2024-06-01 – 2025-06-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-diclofenac-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1983917 | DICLOFENACO SÓDICO 100 MG - HIDROXIDO DE ALUMINIO GEL EQUIVALENTE A200 MG | CAPSULA BLANDA | DICLOFENAC COMBINACIONES | Vigente |
| 19902446 | DICLOFENACO TABLETAS CON RECUBRIMIENTO ENTERICO 50 MG | TABLETA CON RECUBRIMIENTO ENTÉRICO | DICLOFENACO | Vigente |
| 19934565 | CLOFENIL® 75 MG / 3 ML INYECTABLE | SOLUCION INYECTABLE | DICLOFENACO | Vigente |
| 19934768 | DICLOFENACO SODICO 75 MG/ 3 ML | SOLUCION INYECTABLE | DICLOFENACO | Vigente |
| 19934821 | DICLOFENACO 50 MG TABLETAS RECUBIERTAS DE LIBERACIÓN RETARDADA | TABLETA RECUBIERTA | DICLOFENACO | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-diclofenac-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Diclofenac los datos contienen 20 registro(s): 19 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 5 |
| Forma farmacéutica | TABLETA RECUBIERTA | 3 |
| Forma farmacéutica | CAPSULA DE LIBERACION PROLONGADA | 2 |
| Forma farmacéutica | GEL TOPICO | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Forma farmacéutica | TABLETA CON RECUBRIMIENTO ENTÉRICO | 1 |
| Forma farmacéutica | TABLETA CUBIERTA (GRAGEA) | 1 |
| Forma farmacéutica | TABLETA DE LIBERACIÓN MODIFICADA | 1 |
| Forma farmacéutica | otros 3 valor(es) | 3 |
| Titular del registro | PROCAPS S.A. | 2 |
| Titular del registro | GENFAR S.A | 1 |
| Titular del registro | PATMAR S.A. | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | LABORATORIOS LA SANTE S.A. | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Titular del registro | otros 12 valor(es) | 12 |
| Descripción ATC | DICLOFENACO | 14 |
| Descripción ATC | DICLOFENAC | 2 |
| Descripción ATC | DICLOFENAC COMBINACIONES | 1 |
| Descripción ATC | CODEINA | 1 |
| Descripción ATC | otros 1 valor(es) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-diclofenac-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento del modelo (no provienen de un prospecto):** hipertensión, insuficiencia y enfermedad hepática, lesión hepática inducida por fármacos, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, enfermedad cardiovascular, infarto de miocardio, accidente cerebrovascular y enfermedad cerebrovascular, úlcera péptica (incluida la activa), enfermedad inflamatoria intestinal, asma (intrínseca y alérgica), diabetes mellitus, cetoacidosis diabética, trastornos de la coagulación, anemia y hemoglobinopatías, abuso o dependencia de sustancias y queratitis.
- **Interacciones farmacológicas/blancos:** los datos compilados registran 6 interacciones farmacológicas con blancos moleculares: COX-1, COX-2, TRPM3, PPARG, ASIC3 y SLC36A1. No son interacciones medicamentosas clínicas con otros fármacos.
- En población pediátrica deben considerarse especialmente los riesgos gastrointestinales, renales y cardiovasculares de los AINE.

Consultar el prospecto para información de seguridad adicional.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única predicción con literatura (artritis idiopática juvenil) se apoya en estudios pequeños, antiguos y de bajo nivel (L3), sin ensayos registrados, y no representa un reposicionamiento novedoso.

<!-- review:begin co-lic-20261105-diclofenac-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La única predicción con literatura (artritis idiopática juvenil) se apoya en estudios pequeños, antiguos y de bajo nivel (L3), sin ensayos registrados, y no representa un reposicionamiento novedoso. El único registro sanitario en Colombia está cancelado, y las demás predicciones del top 10 son solo del modelo (L5) sin vínculo mecanístico plausible." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-diclofenac-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente ausente.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisión sistemática o comparación con el estándar actual (FAME y biológicos) en artritis idiopática juvenil.
- Evaluar el estado regulatorio.
- Evaluación de seguridad pediátrica (gastrointestinal, renal, cardiovascular) y de las contraindicaciones señaladas por el grafo de conocimiento.

<!-- review:begin co-lic-20261105-diclofenac-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar el estado regulatorio, dado que el único registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-diclofenac-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario en Colombia está cancelado, y las demás predicciones del top 10 son solo del modelo (L5) sin vínculo mecanístico" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "que, en Colombia, estuvo registrado en una combinación con tramadol (producto DICASEN® 50/50)" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

