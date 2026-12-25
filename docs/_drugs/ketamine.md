---
layout: default
title: Ketamine
parent: Evidencia Alta (L1-L2)
nav_order: 365
evidence_level: L1
indication_count: 1
last_modified_at: 2026-11-24
description: "Ketamine: nueva indicación predicha, Trastorno de cefalea (headache disorder) (nivel de evidencia L1). Indicación original: KETAMINA"
monitor_inn: "ketamine"
predicted_indications: ["headache disorder"]
---

# Ketamine
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **1** 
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

## Ketamina: De Uso Anestésico/Inyectable (KETAMINA I.V.) a Trastorno de Cefalea
{: .text-alpha }

## Resumen en Una Frase

Ketamina está registrada en Colombia como solución inyectable (KETAMINA I.V.), y el registro sanitario no detalla una indicación más allá del nombre del producto.
El modelo TxGNN predice que podría ser efectiva para **trastorno de cefalea**,
con **9 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección, aunque la evidencia directa es de tamaño pequeño.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | KETAMINA (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Trastorno de cefalea (headache disorder) |
| Puntaje de Predicción TxGNN | 0.9933 |
| Nivel de Evidencia | L1 (condicionado: ver nota en la conclusión) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ketamine (traducción no oficial): «KETALAR, una mezcla racémica de ketamina, es un antagonista no selectivo y no competitivo del receptor de N-metil-D-aspartato (NMDA), un receptor ionotrópico de glutamato. El principal metabolito circulante de la ketamina (norketamina) demostró actividad sobre el mismo receptor con menor afinidad.» Texto original en inglés: "KETALAR, a racemic mixture of ketamine, is a non-selective, non-competitive antagonist of the N-methyl-D-aspartate (NMDA) receptor, an ionotropic glutamate receptor. The major circulating metabolite of ketamine (norketamine) demonstrated activity at the same receptor with less affinity." ([DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063), versión del 2026-03-27; consultado el 2026-11-19). Según la farmacología conocida, la ketamina es un antagonista del receptor NMDA de glutamato. Este razonamiento se infiere del conocimiento farmacológico general y no del registro proporcionado.

La sensibilización central y la señalización glutamatérgica contribuyen a la migraña, la cefalea en racimos y el dolor de cabeza crónico. El bloqueo de los receptores NMDA podría atenuar la depresión cortical propagada, la transmisión nociceptiva trigeminovascular y el fenómeno de "wind-up" (amplificación progresiva del dolor). Esto ofrece un mecanismo plausible para un efecto analgésico en los trastornos de cefalea.

La indicación original registrada es poco específica, por lo que la relación con la nueva indicación se apoya sobre todo en el mecanismo y en la evidencia clínica. El puntaje TxGNN (0.9933) es solo una predicción computacional y no constituye evidencia clínica.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03081416](https://clinicaltrials.gov/study/NCT03081416) | Fase 3 | Completado | 80 | Ensayo THINK: ketamina intranasal en dosis subdisociativa frente a tratamiento estándar en cefalea aguda en urgencias |
| [NCT05306899](https://clinicaltrials.gov/study/NCT05306899) | Fase 3 | Reclutando | 56 | Ketamina IV de dosis alta (1 mg/kg/h durante 6 h) frente a placebo en cefalea diaria crónica (KetHead); sin resultados aún |
| [NCT02657031](https://clinicaltrials.gov/study/NCT02657031) | Fase 4 | Completado | 54 | Ketamina en dosis baja frente a proclorperazina para cefalea en urgencias |
| [NCT02697071](https://clinicaltrials.gov/study/NCT02697071) | N/A | Completado | 34 | Ketamina subdisociativa frente a placebo en migraña aguda en urgencias |
| [NCT04814381](https://clinicaltrials.gov/study/NCT04814381) | Fase 4 | Completado | 93 | Infusión única de ketamina con sulfato de magnesio en cefalea en racimos crónica refractaria |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Fase 4 | Desconocido | 60 | Ketamina frente a ketorolaco en cefalea tensional aguda |
| [NCT04179266](https://clinicaltrials.gov/study/NCT04179266) | Fase 1/2 | Completado | 23 | Prueba de concepto de espray intranasal de ketamina en cefalea en racimos crónica |
| [NCT04860713](https://clinicaltrials.gov/study/NCT04860713) | Fase 4 | Completado | 5 | Ketamina oral + aspirina frente a rimegepant en cefalea aguda; muestra muy pequeña |
| [NCT02403687](https://clinicaltrials.gov/study/NCT02403687) | N/A | Completado | 300 | Estudio PACE de analgésicos; relevancia indirecta para cefalea |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guía | Headache | Actualización 2025 de la guía de la American Headache Society sobre farmacoterapia parenteral para migraña aguda en urgencias |
| [34703891](https://pubmed.ncbi.nlm.nih.gov/34703891/) | 2021 | Revisión sistemática | J Dent Anesth Pain Med | Eficacia de ketamina en migraña y otras cefaleas primarias frente a placebo y otras intervenciones |
| [35356451](https://pubmed.ncbi.nlm.nih.gov/35356451/) | 2022 | Cohorte retrospectiva | Front Neurol | Infusiones de lidocaína y ketamina en trastornos de cefalea: eficacia, duración y seguridad |
| [36310189](https://pubmed.ncbi.nlm.nih.gov/36310189/) | 2023 | Revisión sistemática y metaanálisis | J Neurol | Tratamiento preventivo de la cefalea en racimos crónica refractaria |
| [34919214](https://pubmed.ncbi.nlm.nih.gov/34919214/) | 2022 | Revisión | Drugs | Tratamiento farmacológico de la cefalea en racimos (ataques agudos y profilaxis) |
| [34894295](https://pubmed.ncbi.nlm.nih.gov/34894295/) | 2021 | Revisión | Curr Pain Headache Rep | Ketamina, lidocaína y otras terapias IV para migraña crónica refractaria |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Revisión | Expert Rev Neurother | Farmacoterapia de la neuralgia del trigémino; ketamina como posible coadyuvante |
| [32410204](https://pubmed.ncbi.nlm.nih.gov/32410204/) | 2020 | Revisión | Curr Neurol Neurosci Rep | Manejo de cefalea pediátrica en urgencias y hospitalización |

Nota: el conjunto de literatura incluye además estudios sobre ketamina en depresión y otros usos, que no respaldan directamente la indicación de cefalea y no se listan aquí.

---

<!-- review:begin co-lt-20261225-ketamine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ketamine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06774274](https://clinicaltrials.gov/study/NCT06774274) | Analgesic Efficacy of Intravenous Ketamine as a Continuous Infusion vs PCA in the Management of Acute Postoperative Pain in Major Orthopedic Surgery. | Phase 4 | Recruiting | 120 | St. Vincent's Foundation University Hospital | 2025-03-01 – 2028-06-15 |
| [NCT02136641](https://clinicaltrials.gov/study/NCT02136641) | Study of Comparison of the Effectiveness of Three Diagrams for Sedation in Spinal Anesthesia | Phase 4 | Completed | 75 | Universidad de Cartagena | 2011-06 – 2012-06 |
| [NCT03525912](https://clinicaltrials.gov/study/NCT03525912) | Neuropsychiatric and Cardiovascular Side Effects in Ketamine Analgesic Infusions | N/A | Completed | 101 | hospital universitario San Vicente Fundacion | 2017-07-01 – 2018-11-14 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ketamine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20041864 | KETAMINA CLORHIDRATO 500 MG/10ML | SOLUCION INYECTABLE | KETAMINA | Vigente |
| 20083397 | KETAKOV® SOLUCION INYECTABLE 50 MG/ ML | SOLUCION INYECTABLE | KETAMINA | Vigente |
| 20241853 | CLORHIDRATO DE KETAMINA SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | KETAMINA | Vigente |
| 49510 | KETAMINA I.V. | SOLUCION INYECTABLE | KETAMINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261105-ketamine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Fabricante: FEPARVI S.A.S. Actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. También se eliminó la línea «Fabricante: FEPARVI S.A.S.», que describía solo el registro de la tabla anterior; los registros actuales tienen distintos titulares (tabla de Información de Mercado en Colombia). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketamine-1 -->

---

<!-- review:begin co-lf-20261225-ketamine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ketamine los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Titular del registro | LABORATORIOS RYAN DE COLOMBIA S.A.S | 1 |
| Titular del registro | LABORATORIOS BLASKOV SAS | 1 |
| Titular del registro | HOLLAND GROUP SAS | 1 |
| Titular del registro | FEPARVI S.A.S. | 1 |
| Descripción ATC | KETAMINA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ketamine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia la ketamina con contraindicación en: hipertensión arterial, hipertensión ocular, hipertensión intracraneal y pseudotumor cerebral; accidente cerebrovascular, enfermedad cerebrovascular e infarto cerebral; infarto de miocardio, isquemia miocárdica, trombosis coronaria y enfermedad arterial coronaria; insuficiencia respiratoria; tirotoxicosis, hipertiroidismo y enfermedad de Graves; delirio; abuso o dependencia de sustancias; y hemoglobinopatías.
- **Interacciones farmacológicas**: se identificaron 111 interacciones. Entre las de nivel moderado figuran morfina (incluida la liposomal), difenoxilato, opio, dronabinol, nabilona, metoclopramida, sibutramina, fentermina, efedrina, fenfluramina, isometepteno y epinefrina tópica. Otras con nivel no clasificado: atropina, anfotericina B, famotidina, omeprazol, cloruro de potasio, ondansetrón y ácido ursodesoxicólico. Predominan combinaciones con depresores del SNC y con agentes simpaticomiméticos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto, ya que no se dispone de esa información en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen varios ensayos clínicos directamente relacionados con cefalea (incluido un ensayo de Fase 3 completado y otro de Fase 3 en curso), junto con revisiones sistemáticas, pero las muestras son pequeñas y no se dispone de resultados. El nivel L1 asignado por el sistema es optimista: solo hay un ECA de Fase 3 completado (n=80) y sus resultados no se han verificado, por lo que el nivel real podría ser menor hasta confirmarlos. Además, el perfil de contraindicaciones cardiovasculares y cerebrovasculares exige cautela.

<!-- review:begin co-lic-20261105-ketamine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado, y el perfil de contraindicaciones cardiovasculares y cerebrovasculares exige cautela." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketamine-2 -->

**Para avanzar se necesita:**
- Revisar los resultados publicados de THINK (NCT03081416) y de los demás ensayos completados, y esperar los de KetHead (NCT05306899).
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones (bloqueante para el cribado de seguridad).
- Confirmar el mecanismo de acción con DrugBank.
- Definir la vía de administración requerida (intravenosa vs. intranasal) y su disponibilidad en Colombia.
- Establecer criterios de exclusión y monitoreo cardiovascular y de presión arterial, y evaluar el riesgo de abuso por ser sustancia controlada.

<!-- review:begin co-lic-20261105-ketamine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Definir la vía de administración requerida (intravenosa vs. intranasal) y su disponibilidad en Colombia, dado que no hay registro vigente." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketamine-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado, y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registro vigente" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

