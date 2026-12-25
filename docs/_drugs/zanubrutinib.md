---
layout: default
title: Zanubrutinib
parent: Solo Predicción del Modelo (L5)
nav_order: 667
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Zanubrutinib: nueva indicación predicha, Leucemia mieloide (nivel de evidencia L5). Indicación original: Agente antineoplásico e inmunomodulador"
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Zanubrutinib: De Agente Antineoplásico a Leucemia Mieloide
{: .text-alpha }

## Resumen en Una Frase

Zanubrutinib es un inhibidor de la tirosina quinasa de Bruton (BTK) de segunda generación, registrado en Colombia como agente antineoplásico e inmunomodulador y utilizado en neoplasias malignas de células B.
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide**, pero solo existe **1 ensayo clínico** de relevancia baja (Fase 1, no evalúa zanubrutinib directamente en leucemia mieloide) y **10 publicaciones** que tratan sobre neoplasias linfoides, por lo que la evidencia es indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Agente antineoplásico e inmunomodulador (el registro sanitario no detalla una indicación específica) |
| Nueva Indicación Predicha | Leucemia mieloide |
| Puntaje de Predicción TxGNN | 0.9965 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zanubrutinib (traducción no oficial): «El zanubrutinib es un inhibidor de molécula pequeña de la tirosina cinasa de Bruton (BTK). El zanubrutinib forma un enlace covalente con un residuo de cisteína en el sitio activo de la BTK, lo que provoca la inhibición de la actividad de la BTK. La BTK es una molécula de señalización de las vías del receptor de antígenos de los linfocitos B (BCR) y de los receptores de citocinas.» Texto original en inglés: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), versión del 2026-09-04; consultado el 2026-11-19). Según la información conocida, zanubrutinib es un inhibidor de BTK de segunda generación, más selectivo que ibrutinib y acalabrutinib. Su eficacia está documentada en neoplasias de células B: leucemia linfocítica crónica/linfoma linfocítico pequeño (LLC/LLP), macroglobulinemia de Waldenström y linfoma de células del manto.

La leucemia mieloide es una neoplasia de la línea mieloide, no linfoide. El puntaje alto del modelo (0.9965) probablemente refleja la cercanía en la red de conocimiento con términos generales de leucemia, y no un mecanismo validado en células mieloides. Existe literatura preclínica que sugiere un papel de la señalización dependiente de BTK en la leucemia mieloide aguda, pero ninguna de las publicaciones recuperadas evalúa zanubrutinib en esta enfermedad.

Por ello, la plausibilidad mecanística es limitada e indirecta. Se trata de una hipótesis que requiere validación preclínica antes de justificar estudios clínicos.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Fase 1 | Completado | 86 | Escalamiento de dosis de PRT2527 (inhibidor de CDK9) en monoterapia y combinado con zanubrutinib o venetoclax en neoplasias hematológicas en recaída/refractarias. Relevancia baja (grado C): no es un ensayo de zanubrutinib en leucemia mieloide y aporta, como máximo, datos indirectos de seguridad y combinación. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | ECA (Fase 3) | J Clin Oncol | SEQUOIA: zanubrutinib vs. bendamustina + rituximab en LLC/LLP sin tratamiento previo, seguimiento mediano de 5 años |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Cohorte (Fase 2) | Lancet Haematol | Zanubrutinib en neoplasias de células B con intolerancia a otros inhibidores de BTK |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Cohorte | Blood Adv | Buena tolerabilidad y eficacia en LLC/LLP intolerante a ibrutinib/acalabrutinib (resultados actualizados) |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Cohorte | Blood Adv | Análisis de varios estudios en LLC/LLP con del(17p) y/o mutación TP53 (N = 301) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Revisión | Pharmaceutics | Inhibidores de tirosina quinasa en leucemias crónicas (LMC y LLC) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Revisión | Leukemia | Manejo de la macroglobulinemia de Waldenström con inhibidores de BTK |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Revisión | Clin Lymphoma Myeloma Leuk | Reactivación del virus de la hepatitis B en pacientes que reciben inhibidores de BTK |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Revisión | Cancers | Hipogammaglobulinemia y riesgo de infección con inhibidores de BTK en LLC |
| [38288815](https://pubmed.ncbi.nlm.nih.gov/38288815/) | 2024 | Revisión | Anti-Cancer Agents Med Chem | Metodología de síntesis de fármacos anticancerígenos aprobados por la FDA (2018-2021); sin evidencia clínica para esta indicación |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Reporte de caso | Front Immunol | Coexistencia de macroglobulinemia de Waldenström y leucemia linfoblástica aguda B |

Ninguna de estas publicaciones evalúa zanubrutinib en leucemia mieloide; casi todas se refieren a neoplasias de células B.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20262984 | BRUKINSA® 80MG CAPSULAS | CAPSULA DURA | ZANUBRUTINIB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de BTK) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial; función hepática y renal. Según la literatura recuperada, vigilar también infecciones, niveles de inmunoglobulinas y reactivación del virus de la hepatitis B |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-zanubrutinib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Zanubrutinib los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | BEONE MEDICINES I GMBH | 1 |
| Descripción ATC | ZANUBRUTINIB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-zanubrutinib-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en la base consultada. Entre las principales, de nivel **Mayor**: aprepitant, ácido acetilsalicílico, dexametasona, claritromicina, cobicistat, deferasirox, deferiprona, samario (153Sm) lexidronam, ibritumomab tiuxetán y tositumomab (I-131). De nivel **Moderado**: cimetidina, metreleptina, miconazol, clotrimazol, dexfenfluramina, fenfluramina, fenilbutirato de glicerol, sibutramina, troglitazona y cloruro de estroncio Sr-89.
- **Otros riesgos descritos en la literatura**: reactivación del virus de la hepatitis B e infecciones por hipogammaglobulinemia con inhibidores de BTK.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es alto, pero no hay estudios que evalúen zanubrutinib en leucemia mieloide: la evidencia disponible es indirecta y corresponde a neoplasias linfoides (nivel L4).

<!-- review:begin co-lic-20261105-zanubrutinib-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El puntaje del modelo es alto, pero no hay estudios que evalúen zanubrutinib en leucemia mieloide: la evidencia disponible es indirecta y corresponde a neoplasias linfoides (nivel L4). Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-zanubrutinib-2 -->

**Para avanzar se necesita:**
- Estudios preclínicos que demuestren dependencia de BTK y actividad de zanubrutinib en modelos de leucemia mieloide
- Datos detallados del mecanismo de acción
- Prospecto con advertencias y contraindicaciones oficiales (INVIMA)
- Revisar el registro del ensayo NCT05665530 para confirmar las poblaciones incluidas
- Evaluación de seguridad de las interacciones de nivel mayor antes de cualquier estudio clínico

<!-- review:begin co-lic-20261031-zanubrutinib-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria en Colombia (registro cancelado) / Revisar el registro del ensayo NCT05665530 para confirmar las poblaciones incluidas" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-zanubrutinib-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registro cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

