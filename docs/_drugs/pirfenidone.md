---
layout: default
title: Pirfenidone
parent: Solo Predicción del Modelo (L5)
nav_order: 517
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-23
monitor_inn: "pirfenidone"
predicted_indications: ["extracutaneous mastocytoma", "dermatofibrosarcoma protuberans", "aggressive systemic mastocytosis", "heart fibrosarcoma", "conventional fibrosarcoma", "autosomal recessive familial Mediterranean fever", "kidney fibrosarcoma", "hepatic infarction", "fibroblastic neoplasm", "low grade fibromyxoid sarcoma"]
description: "Pirfenidone: nueva indicación predicha, Extracutaneous mastocytoma (nivel de evidencia L5). Indicación original: PIRFENIDONA"
---

# Pirfenidone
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

## Pirfenidone: Extracutaneous mastocytoma
{: .text-alpha }

## Resumen en Una Frase

Pirfenidona es un fármaco antifibrótico registrado en Colombia bajo el nombre ESBRIET®. El modelo TxGNN predice que podría ser efectivo para **neoplasia fibroblástica**, pero la evidencia es muy limitada: **ningún ensayo clínico** y **6 publicaciones**, todas preclínicas, reportes de caso o un estudio piloto de relevancia no confirmada.

<!-- review:begin co-lic-20261105-pirfenidone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Pirfenidona es un fármaco antifibrótico registrado en Colombia bajo el nombre ESBRIET®, cuyos registros sanitarios figuran actualmente como cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pirfenidone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PIRFENIDONA |
| Nueva Indicación Predicha | Extracutaneous mastocytoma |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 17) |
| Número de Registros Sanitarios | 17 (vigentes: 12) |
| Decisión Recomendada | Hold |

**Nota sobre la selección de la indicación:** la primera predicción del modelo (rank 1) es *mastocitoma extracutáneo* (0.9971), pero no tiene ningún respaldo clínico ni bibliográfico (L5). Se presenta aquí la predicción de rank 9, *neoplasia fibroblástica*, por ser la única de las 10 predicciones con literatura asociada. Las demás predicciones se resumen al final de la sección de conclusión.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pirfenidone (traducción no oficial): «No se ha establecido el mecanismo de acción de la pirfenidona en el tratamiento de la FPI.» Texto original en inglés: "The mechanism of action of pirfenidone in the treatment of IPF has not been established." ([DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e), versión del 2025-12-05; consultado el 2026-11-19). Según la información conocida, la pirfenidona es un agente antifibrótico y antiinflamatorio oral no citotóxico. Los estudios compilados indican que inhibe la acción de factores de crecimiento como TGF-β1, PDGF, EGF y FGF, lo que reduce la activación de fibroblastos y la síntesis de colágeno.

La relación con la nueva indicación se basa en esa biología compartida: las neoplasias fibroblásticas implican proliferación de fibroblastos, y la pirfenidona frena la transformación de fibroblastos en miofibroblastos inducida por TGF-β1. En fibroblastos derivados de la enfermedad de Dupuytren (un trastorno fibroproliferativo benigno) se observó esta inhibición, incluida la de vías de señalización no-SMAD.

Esta plausibilidad es **indirecta y preclínica**. Funciona para trastornos fibroblásticos benignos, pero no demuestra actividad contra tumores malignos. Además, dos reportes de caso describen un posible **señal de seguridad en sentido contrario** (un sarcoma pleomórfico indiferenciado tras el uso de pirfenidona y dermatofibromas eruptivos agravados por pirfenidona más micofenolato).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12907346](https://pubmed.ncbi.nlm.nih.gov/12907346/) | 2003 | Estudio clínico piloto (relevancia sin confirmar) | Am J Gastroenterol | Proyecto piloto sobre tumores desmoides en poliposis adenomatosa familiar para evaluar la eficacia de la pirfenidona, antifibrótico no citotóxico |
| [27835939](https://pubmed.ncbi.nlm.nih.gov/27835939/) | 2016 | Estudio in vitro | BMC Musculoskelet Disord | La pirfenidona inhibe la acción mediada por TGF-β1 en fibroblastos derivados de la enfermedad de Dupuytren |
| [30927912](https://pubmed.ncbi.nlm.nih.gov/30927912/) | 2019 | Estudio mecanístico in vitro | BMC Musculoskelet Disord | Efecto de la pirfenidona sobre vías no-SMAD estimuladas por TGF-β1 en fibroblastos de Dupuytren |
| [35129055](https://pubmed.ncbi.nlm.nih.gov/35129055/) | 2022 | Estudio preclínico/traslacional | Pharm Dev Technol | Evalúa la pirfenidona como antifibrótico inyectable local para la enfermedad de Dupuytren |
| [29702057](https://pubmed.ncbi.nlm.nih.gov/29702057/) | 2018 | Reporte de caso (posible señal de seguridad) | Perm J | Sarcoma pleomórfico indiferenciado tras el uso de pirfenidona |
| [32572469](https://pubmed.ncbi.nlm.nih.gov/32572469/) | 2020 | Reporte de caso (posible señal de seguridad) | Rheumatology (Oxford) | Dermatofibromas eruptivos múltiples agravados por micofenolato y pirfenidona en un paciente con esclerosis sistémica |

---

<!-- review:begin co-lt-20261225-pirfenidone-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Pirfenidone como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05321420](https://clinicaltrials.gov/study/NCT05321420) | LYT-100 in Patients With Idiopathic Pulmonary Fibrosis (IPF) | Phase 2 | Active Not Recruiting | 240 | Fundacion Cardiomet CEQUIN · Instituto Neumologico del Oriente S.A. · Centro de Investigaciones Clinicas S.A.S | 2022-07-22 – 2025-12-31 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-pirfenidone-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20095491 | PIRFENEX | TABLETA RECUBIERTA | PIRFENIDONA | Vigente |
| 20162688 | ESBRIET® PIRFENIDONA | TABLETA | PIRFENIDONA | Vigente |
| 20201009 | ESGRINIL® 267 MG CAPSULAS DURAS | CAPSULA DURA | PIRFENIDONA | Vigente |
| 20201017 | ESGRINIL® 801 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | PIRFENIDONA | Vigente |
| 20210999 | ESBRIET TABLETAS RECUBIERTAS 267MG | TABLETA RECUBIERTA | PIRFENIDONA | Vigente |

Se muestran 5 de 17 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-pirfenidone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Pirfenidone los datos contienen 17 registro(s): 12 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 10 |
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | HB HUMAN BIOSCIENCE S.A.S. | 3 |
| Titular del registro | ASOFARMA S.A.I Y C | 2 |
| Titular del registro | HETERO LABS LIMITED | 2 |
| Titular del registro | CIPLA LTD | 1 |
| Titular del registro | F. HOFFMANN-LA ROCHE LTD | 1 |
| Titular del registro | F. HOFFMANN - LA ROCHE LTD. | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | PIRFENIDONA | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-pirfenidone-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** se identificaron 109 interacciones registradas; las 20 primeras listadas son de nivel moderado: bupropión, omeprazol, cimetidina, eliglustat, ácido obeticólico, oxandrolona, naltrexona, lansoprazol, miconazol, nitisinona, esomeprazol, fenilbutirato de glicerol, rolapitant, deferasirox, ticlopidina, lumefantrina, disulfiram, primaquina, tiabendazol e ivacaftor.
- **Señales de la literatura:** dos reportes de caso (sarcoma pleomórfico indiferenciado y dermatofibromas agravados) sugieren una posible señal de seguridad que requiere evaluación antes de considerar el uso en tumores fibroblásticos.
- **Hepatotoxicidad:** la pirfenidona conlleva una advertencia de hepatotoxicidad, relevante en enfermedad hepática.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en evidencia preclínica indirecta y en reportes de caso que incluso apuntan a un posible riesgo. No hay ensayos clínicos; el medicamento está comercializado en Colombia y cuenta con registros sanitarios vigentes.

<!-- review:begin co-lic-20261125-pirfenidone-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "el medicamento está comercializado en Colombia y cuenta con 8 registros sanitarios vigentes." Corregido según los datos del INVIMA: el número de registros vigentes cambió (se agregaron registros de HB HUMAN BIOSCIENCE y MSN); se eliminó la cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-pirfenidone-1 -->

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de INVIMA y los datos del mecanismo de acción desde DrugBank.
- Estudios preclínicos en modelos tumorales (no solo fibróticos benignos) que confirmen o descarten actividad antitumoral.
- Evaluar con detalle la señal de seguridad de los reportes de caso (sarcoma y dermatofibromas).
- Aclarar el estatus regulatorio en Colombia.
- Confirmar la relevancia del piloto en tumores desmoides (PMID 12907346).

<!-- review:begin co-lic-20261125b-pirfenidone-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "(motivo de la cancelación y posibilidad de nuevo registro)" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-pirfenidone-1 -->

**Otras predicciones del modelo (todas L5, Hold, sin ensayos ni literatura):** mastocitoma extracutáneo (0.9971), dermatofibrosarcoma protuberans (0.9941), mastocitosis sistémica agresiva (0.9933), fibrosarcoma de corazón (0.9929), fibrosarcoma convencional (0.9926), fiebre mediterránea familiar autosómica recesiva (0.9925), fibrosarcoma de riñón (0.9924), infarto hepático (0.9924) y sarcoma fibromixoide de bajo grado (0.9919). En varias de ellas existen terapias establecidas (por ejemplo, imatinib en dermatofibrosarcoma; colchicina y bloqueadores de IL-1 en fiebre mediterránea familiar).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyos registros sanitarios figuran actualmente como cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 3 → 8 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e) |
| 2026-11-25 | Eliminado: «8» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Eliminado: «(motivo de la cancelación y posibilidad de nuevo registro)» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

