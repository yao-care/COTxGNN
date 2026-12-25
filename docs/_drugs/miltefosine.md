---
layout: default
title: Miltefosine
parent: Solo Predicción del Modelo (L5)
nav_order: 446
evidence_level: L5
indication_count: 3
monitor_inn: "Miltefosine"
predicted_indications: ["echinococcus granulosus infectious disease", "alveolar echinococcosis", "Smouldering systemic mastocytosis"]
last_modified_at: 2026-11-25
description: "Miltefosine: nueva indicación predicha, Enfermedad infecciosa por Echinococcus granulosus (echinococcus granulosus infectious disease) (nivel de evidencia L5). Indicación original: MILTEFOSINA"
---

# Miltefosine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Miltefosine: Enfermedad infecciosa por Echinococcus granulosus (echinococcus granulosus infectious disease)
{: .text-alpha }

## Resumen en Una Frase

Miltefosina es un alquilfosfocolina con actividad antiparasitaria, con registros sanitarios vigentes en Colombia cuyo texto de indicación solo indica el nombre del principio activo ("MILTEFOSINA"), sin detallar la enfermedad.
El modelo TxGNN predice que podría ser efectivo para la **enfermedad infecciosa por Echinococcus granulosus**, pero **no hay ensayos clínicos ni publicaciones** que estudien directamente esta enfermedad: la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MILTEFOSINA |
| Nueva Indicación Predicha | Enfermedad infecciosa por Echinococcus granulosus (echinococcus granulosus infectious disease) |
| Puntaje de Predicción TxGNN | 0.9941 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Miltefosine (traducción no oficial): «La miltefosina es un agente antileishmaniásico. […] Se desconoce el modo de acción específico de la miltefosina contra las especies de Leishmania. Es probable que el mecanismo de acción de la miltefosina implique la interacción con lípidos (fosfolípidos y esteroles), incluidos los lípidos de membrana, la inhibición de la citocromo c oxidasa (función mitocondrial) y una muerte celular similar a la apoptosis.» Texto original en inglés: "Miltefosine is an anti-leishmanial agent. […] The specific mode of action of miltefosine against Leishmania species is unknown. The mechanism of action of miltefosine is likely to involve interaction with lipids (phospholipids and sterols), including membrane lipids, inhibition of cytochrome c oxidase (mitochondrial function), and apoptosis-like cell death." ([DailyMed: Impavido (miltefosine) prescribing information, Profounda, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcb387ac-2e90-4f5e-94b2-d3635190678e), versión del 2026-10-08; consultado el 2026-11-19). Según la información conocida, la miltefosina es un alquilfosfocolina con actividad antiparasitaria de amplio espectro; se utiliza en leishmaniasis y en infecciones por amebas de vida libre. Se describe que altera el metabolismo lipídico, la señalización de membrana (por ejemplo, la vía PI3K/Akt) y la homeostasis del calcio en los parásitos. En las bases farmacológicas consultadas, su diana humana registrada es AKT1.

La relación con la nueva indicación es de plausibilidad biológica: una extensión de esta actividad antiparasitaria a las fases larvarias de los cestodos (protoescólices) es posible. Sin embargo, esto es solo una hipótesis. Ningún estudio aportado evalúa la miltefosina frente a *E. granulosus*, y el alto puntaje de TxGNN es una predicción computacional sin validación clínica.

Como contexto, otras dos predicciones del modelo (equinococosis alveolar y mastocitosis sistémica indolente "smouldering") también carecen de evidencia directa. Para la equinococosis alveolar, el único artículo recuperado (PMID 16940089) estudió itraconazol, metiazol y nitazoxanida in vitro, no miltefosina.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta enfermedad.

<!-- review:begin co-lt-20261225-miltefosine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Miltefosine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01462500](https://clinicaltrials.gov/study/NCT01462500) | Pharmacokinetics of Miltefosine in Children and Adults | Phase 4 | Completed | 60 | Corporación Centro Internacional de entrenamiento e Investigaciónes Médicas | 2011-10 – 2015-12 |
| [NCT00471705](https://clinicaltrials.gov/study/NCT00471705) | Efficacy and Safety of Miltefosine or Thermotherapy for Cutaneous Leishmaniasis in Colombia. | Phase 3 | Completed | 437 | Program for Research and Control in Tropical Diseases - PECET | 2006-06 – 2009-12 |
| [NCT02687971](https://clinicaltrials.gov/study/NCT02687971) | Thermotherapy + a Short Course of Miltefosine for the Treatment of Uncomplicated Cutaneous Leishmaniasis in the New World¨ | Phase 2 | Completed | 130 | Programa de Estudios y Control de Enfermedades Tropicales (PECET), Universidad de Antioquia | 2016-12 – 2019-09-10 |
| [NCT07149753](https://clinicaltrials.gov/study/NCT07149753) | Pilot Study: Miltefosine Gel (G-MTF) in Patients With Cutaneous Leishmaniasis | Phase 1 | Not Yet Recruiting | 15 | Calle 158 No. 20-95 Cañaveral | 2026-01-01 – 2026-08-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-miltefosine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20131141 | ANTYLEX 50 MG CAPSULAS | CAPSULA DURA | MILTEFOSINA | Vigente |
| 20228850 | ANTYLEX® 10 | CAPSULA DURA | MILTEFOSINA | Vigente |
| 20299349 | MILTEFOSINA 50 MG CÁPSULA DURA | CAPSULA DURA | MILTEFOSINA | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Los registros de la tabla son de producto de un solo principio activo; entre los titulares figuran GENYX S.A.S. y MACLEODS PHARMACEUTICALS LIMITED.

<!-- review:begin co-lic-20261125-miltefosine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambos registros son de producto de un solo principio activo, están vigentes y pertenecen a GENYX S.A.S." Corregido según los datos del INVIMA: hay un registro adicional vigente de otro titular (MILTEFOSINA 50 MG CÁPSULA DURA, MACLEODS PHARMACEUTICALS LIMITED); se eliminó la cifra fija («Ambos»). Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-12-01: se eliminaron cifras o estados fijos de los registros sanitarios; el estado actual está en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-miltefosine-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Consultar las advertencias y precauciones del prospecto |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

La miltefosina también tiene usos descritos en oncología (uso tópico en metástasis cutáneas de cáncer de mama y designación huérfana en la UE para linfoma cutáneo de células T), por lo que se incluye esta sección.

<!-- review:begin co-lf-20261225-miltefosine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Miltefosine los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 3 |
| Titular del registro | GENYX S.A.S. | 2 |
| Titular del registro | MACLEODS PHARMACEUTICALS LIMITED | 1 |
| Descripción ATC | MILTEFOSINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-miltefosine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones registradas en el grafo de conocimiento** (relaciones del grafo de conocimiento TxGNN/PrimeKG, no texto de prospecto): síndrome de Sjögren-Larsson y eritrodermia ictiosiforme congénita.
- **Interacciones farmacológicas**: la consulta se completó y solo mostró una relación farmacológica con la diana AKT1 (AKT serina/treonina quinasa 1). No se identificaron interacciones con otros fármacos ni niveles de gravedad.

No se dispone de advertencias principales ni de contraindicaciones del prospecto; consultar el prospecto para el resto de la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción (0.9941) es solo computacional: no hay ensayos clínicos ni literatura que estudien la miltefosina en la infección por *E. granulosus*, por lo que el nivel de evidencia es L5. Además, faltan datos de seguridad del prospecto y del mecanismo de acción.

**Para avanzar se necesita:**
- Estudios preclínicos in vitro e in vivo de la miltefosina frente a protoescólices y metacestodos de *Echinococcus*
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad
- Confirmar el mecanismo de acción desde fuentes como DrugBank
- Aclarar la indicación autorizada en Colombia, ya que el texto del registro solo menciona el nombre del principio activo
- Comparar con los tratamientos actuales (benzimidazoles, como albendazol) para justificar el valor añadido

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Impavido (miltefosine) prescribing information, Profounda, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcb387ac-2e90-4f5e-94b2-d3635190678e) |
| 2026-12-01 | «Ambos registros son de producto de un solo principio activo, están vig…» → «Todos los registros son de producto de un solo principio activo y está…» | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

