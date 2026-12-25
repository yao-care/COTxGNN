---
layout: default
title: Ertapenem
parent: Solo Predicción del Modelo (L5)
nav_order: 262
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ertapenem: nueva indicación predicha, Artritis bacteriana (nivel de evidencia L5). Indicación original: Ertapenem"
monitor_inn: "ERTAPENEM"
predicted_indications: ["bacterial arthritis"]
---

# Ertapenem
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Ertapenem: De Antibiótico Carbapenémico (indicación no detallada en el registro) a Artritis Bacteriana
{: .text-alpha }

## Resumen en Una Frase

Ertapenem es un antibiótico carbapenémico inyectable. Sus registros sanitarios en Colombia solo consignan el nombre del principio activo, sin una indicación detallada. El modelo TxGNN predice que podría ser efectivo para **artritis bacteriana**, pero hoy no hay **ningún ensayo clínico** para esta indicación y la literatura disponible (**10 publicaciones**) consiste sobre todo en reportes de caso, estudios observacionales y estudios in vitro.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ertapenem (el registro solo menciona el nombre del principio activo, sin indicación detallada) |
| Nueva Indicación Predicha | Artritis bacteriana |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ertapenem (traducción no oficial): «El ertapenem sódico es un antibiótico carbapenémico. […] El ertapenem tiene actividad in vitro contra bacterias aerobias y anaerobias grampositivas y gramnegativas. La actividad bactericida del ertapenem se debe a la inhibición de la síntesis de la pared celular y está mediada por la unión del ertapenem a las proteínas de unión a penicilina (PBP).» Texto original en inglés: "Ertapenem sodium is a carbapenem antibiotic. […] Ertapenem has in vitro activity against Gram-positive and Gram-negative aerobic and anaerobic bacteria. The bactericidal activity of ertapenem results from the inhibition of cell wall synthesis and is mediated through ertapenem binding to penicillin binding proteins (PBPs)." ([DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22), versión del 2026-02-04; consultado el 2026-11-19). Por conocimiento general, ertapenem es un carbapenémico de amplio espectro. Inhibe la síntesis de la pared celular bacteriana al unirse a las proteínas fijadoras de penicilina, y actúa contra bacterias grampositivas, gramnegativas y anaerobias. Además, alcanza una penetración en hueso y articulaciones suficiente para su uso en terapia parenteral ambulatoria.

La artritis bacteriana (séptica) la causan microorganismos como *Klebsiella pneumoniae*, *Prevotella*, *Citrobacter* y enterobacterias productoras de BLEE, que están dentro del espectro de ertapenem. Por eso la predicción es plausible desde el punto de vista mecanístico. Sin embargo, se trata de una extensión de su actividad antibacteriana ya conocida y no de un mecanismo nuevo de reposicionamiento.

El puntaje de 0.9972 es solo una predicción del modelo. No sustituye la evidencia clínica, y no hay ensayos registrados para esta indicación.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para artritis bacteriana.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24709258](https://pubmed.ncbi.nlm.nih.gov/24709258/) | 2014 | Cohorte retrospectiva | Antimicrob Agents Chemother | Seguridad y eficacia de ertapenem ambulatorio a largo plazo en 306 pacientes. Las indicaciones incluyeron infecciones óseas y articulares, pero no es específico de artritis. |
| [22233826](https://pubmed.ncbi.nlm.nih.gov/22233826/) | 2011 | Reporte de caso | J Chemother | Artritis séptica de muñeca por *Klebsiella pneumoniae* tratada con éxito con ertapenem y levofloxacino. |
| [31352398](https://pubmed.ncbi.nlm.nih.gov/31352398/) | 2019 | Reporte de caso | BMJ Case Rep | Osteomielitis por *Citrobacter koseri* con artritis séptica en pie diabético, tratada con éxito con ertapenem. |
| [31220276](https://pubmed.ncbi.nlm.nih.gov/31220276/) | 2019 | Cohorte (10 pacientes) | J Antimicrob Chemother | Terapia supresora subcutánea con β-lactámicos en infecciones óseas y articulares. Ertapenem no es el único foco. |
| [31585203](https://pubmed.ncbi.nlm.nih.gov/31585203/) | 2020 | Reporte de caso con revisión | Anaerobe | Artritis séptica y osteomielitis de hombro por *Clostridium paraputrificum*. Es contexto de la enfermedad, no evalúa ertapenem directamente. |
| [37578166](https://pubmed.ncbi.nlm.nih.gov/37578166/) | 2023 | Reporte de caso con revisión | J Investig Med High Impact Case Rep | Artritis séptica por *Prevotella bivia*. Es contexto de la enfermedad. |
| [38924836](https://pubmed.ncbi.nlm.nih.gov/38924836/) | 2024 | In vitro / preclínico | Diagn Microbiol Infect Dis | Auranofina restablece la sensibilidad de *E. coli* resistente a carbapenémicos frente a ertapenem. |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Epidemiología retrospectiva | Clin Lab | Distribución de patógenos y resistencia en infecciones óseas y articulares en niños. Evidencia indirecta. |
| [41878879](https://pubmed.ncbi.nlm.nih.gov/41878879/) | 2026 | Observacional retrospectivo | J Antimicrob Chemother | Temocilina como alternativa a los carbapenémicos en infecciones óseas y articulares por enterobacterias resistentes. Ertapenem no es la intervención. |

Una décima publicación sobre hidradenitis supurativa (PMID 29183082) se excluyó de la tabla por no ser relevante para artritis bacteriana.

<!-- review:begin co-lic-20261105-ertapenem-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los dos registros figuran como **cancelados**, por lo que actualmente no hay registros vigentes de ertapenem en Colombia en los datos compilados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ertapenem-1 -->

---

<!-- review:begin co-lt-20261225-ertapenem-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ertapenem como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03891433](https://clinicaltrials.gov/study/NCT03891433) | Piperacillin/Tazobactam Versus Carbapenems in Non-bacteremic UTI Due to -ESBL-producing Enterobacteriaceae | Phase 4 | Suspended | 198 | Universidad del Norte´s Hospital | 2019-04-01 – 2026-04-01 |
| [NCT00366249](https://clinicaltrials.gov/study/NCT00366249) | Study Evaluating the Safety and Efficacy of a Once-daily Dose of Tigecycline vs Ertapenem in Diabetic Foot Infections (DFI) With a Substudy in Patient… | Phase 3 | Completed | 1061 | Bogotá | 2007-01 – 2009-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ertapenem-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20086217 | ERTAPENEM 1G | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | ERTAPENEM | Vigente |
| 20117466 | ERTAGRAM® 1 G | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | ERTAPENEM | Vigente |
| 20163864 | ERTAPENEM 1G/VIAL POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | ERTAPENEM | Vigente |
| 20179940 | ERTAPENEM SODICO 1G/VIAL. | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | ERTAPENEM | Vigente |
| 20255794 | ERTAPENEM POLVO PARA RECONSTITUIR | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | ERTAPENEM | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ertapenem-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ertapenem los datos contienen 5 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 4 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | NORSTRAY & NUART S.A.S. | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Titular del registro | ANTIBIOTICOS DA COLOMBIA S.A.S | 1 |
| Titular del registro | VICARFARMACEUTICA S.A. | 1 |
| Titular del registro | HOLLAND GROUP S.A.S | 1 |
| Descripción ATC | ERTAPENEM | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ertapenem-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no según el prospecto):** epilepsia, enfermedad renal, piouréter, colitis por *Clostridium difficile* y enterocolitis necrosante perinatal.
- **Interacciones farmacológicas:** se identificaron 38 interacciones en total, de las cuales se dispone de detalle para 20.
  - **Mayor:** bupropión.
  - **Moderadas:** ácido picosulfúrico, polietilenglicol 3350 con electrolitos y sulfato de sodio.
  - **Nivel no determinado:** entre otros, vancomicina, metronidazol, doxiciclina, morfina, metformina, omeprazol, pantoprazol y prednisona.

Para advertencias y contraindicaciones oficiales, consultar el prospecto, que no estuvo disponible para este informe.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos para artritis bacteriana. La evidencia consiste en reportes de caso, cohortes indirectas y estudios in vitro, y el puntaje alto del modelo es solo una predicción. Además, el medicamento está comercializado en Colombia y cuenta con registros sanitarios vigentes.

<!-- review:begin co-lic-20261112-ertapenem-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "los 2 registros sanitarios (de 2) están vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-ertapenem-1 -->

**Para avanzar se necesita:**
- Ensayos clínicos o estudios comparativos de ertapenem específicos en artritis séptica.
- Obtener y analizar el prospecto (advertencias y contraindicaciones), cuya ausencia bloquea el tamizaje de seguridad.
- Confirmar los datos del mecanismo de acción en DrugBank.
- Aclarar la situación regulatoria en Colombia.
- Verificar la compatibilidad de vía y forma farmacéutica para la nueva indicación.

<!-- review:begin co-lic-20261105-ertapenem-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria en Colombia, pues no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ertapenem-2 -->

Como nota adicional, la segunda indicación predicha (infección por *Staphylococcus aureus*, en combinación con cefazolina) tiene más respaldo, con un ensayo de Fase 2 (NCT04886284) y uno de Fase 4 (NCT07148960) en curso. Podría evaluarse como alternativa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los dos registros figuran como **cancelados**, por lo que actualmente no hay registros vigentes de ertapenem en Colombia en los datos compil" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "pues no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

