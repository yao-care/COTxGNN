---
layout: default
title: Busulfan
parent: Evidencia Alta (L1-L2)
nav_order: 123
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-25
description: "Busulfan: nueva indicación predicha, Síndrome mielodisplásico (nivel de evidencia L1). Indicación original: No especificada en los registros"
monitor_inn: "BUSULFAN"
predicted_indications: ["myelodysplastic syndrome", "refractory cytopenia of childhood", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "seborrheic keratosis", "feline acquired immunodeficiency syndrome"]
---

# Busulfan
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **10** 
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

## Busulfán: De Indicación Registrada No Especificada a Síndrome Mielodisplásico
{: .text-alpha }

## Resumen en Una Frase

Busulfán es un agente alquilante bifuncional que cuenta con registros sanitarios en Colombia, aunque el texto de indicación aprobada solo repite el nombre del fármaco, por lo que no es posible precisar su uso original según los registros.
El modelo TxGNN predice que podría ser efectivo para el **síndrome mielodisplásico (SMD)**, con **más de 40 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección, casi siempre como agente de acondicionamiento previo al trasplante de células madre hematopoyéticas.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (el texto registrado solo dice "BUSULFAN") |
| Nueva Indicación Predicha | Síndrome mielodisplásico |
| Puntaje de Predicción TxGNN | 0.9962 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Busulfan (traducción no oficial): «El busulfano es un agente alquilante bifuncional en el que dos grupos metanosulfonato lábiles están unidos a los extremos opuestos de una cadena alquílica de cuatro carbonos. En medios acuosos, el busulfano se hidroliza y libera los grupos metanosulfonato.» Texto original en inglés: "Busulfan is a bifunctional alkylating agent in which two labile methanesulfonate groups are attached to opposite ends of a four-carbon alkyl chain. In aqueous media, busulfan hydrolyzes to release the methanesulfonate groups." ([DailyMed: busulfan prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=086a715e-4958-4bb5-9ebd-86171e6b6203), versión del 2026-07-29; consultado el 2026-11-19). Según el conocimiento farmacológico general, el busulfán es un agente alquilante bifuncional que genera enlaces cruzados en el ADN y produce mieloablación. Su eficacia como agente citotóxico sobre las células hematopoyéticas está ampliamente comprobada.

En el síndrome mielodisplásico, el busulfán no se usa como tratamiento modificador de la enfermedad por sí solo. Es la base de muchos regímenes de acondicionamiento previos al trasplante alogénico de células madre hematopoyéticas (alo-TCMH), que es la única opción potencialmente curativa. El fármaco erradica el clon maligno y crea espacio en la médula ósea para que prospere el injerto del donante.

Por ello, la predicción es razonable en términos mecanísticos, pero debe interpretarse como "busulfán como componente del acondicionamiento para trasplante en SMD", no como un nuevo tratamiento independiente.

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes (de un total superior a 40 registrados para esta indicación):

<!-- review:begin co-lic-20261105-busulfan-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros figuran como cancelados, por lo que actualmente no hay producto con registro vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-busulfan-1 -->

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00005866](https://clinicaltrials.gov/study/NCT00005866) | Fase 3 | Completado | 240 | Compara busulfán-TBI frente a ciclofosfamida-TBI en SMD avanzado o LMA relacionada con SMD, con trasplante de hermano HLA idéntico |
| [NCT00822393](https://clinicaltrials.gov/study/NCT00822393) | Fase 3 | Completado | 570 | Acondicionamiento con treosulfán frente a busulfán de intensidad reducida en LMA o SMD no aptos para regímenes estándar |
| [NCT04708054](https://clinicaltrials.gov/study/NCT04708054) | Fase 2/3 | Reclutando | 324 | Venetoclax añadido a régimen fraccionado de busulfán en LMA y SMD de alto riesgo |
| [NCT05453552](https://clinicaltrials.gov/study/NCT05453552) | Fase 2/3 | Desconocido | 242 | G-CSF + decitabina + BuCy frente a G-CSF + decitabina + BuF en SMD de alto riesgo |
| [NCT04713956](https://clinicaltrials.gov/study/NCT04713956) | Fase 2/3 | Desconocido | 242 | Mismo esquema comparativo en RAEB-1, RAEB-2 y LMA secundaria a SMD |
| [NCT00502905](https://clinicaltrials.gov/study/NCT00502905) | Fase 2 | Completado | 200 | Busulfán intravenoso con fludarabina antes de trasplante alogénico en LMA y SMD |
| [NCT02250937](https://clinicaltrials.gov/study/NCT02250937) | Fase 2 | Activo, sin reclutar | 116 | Venetoclax con busulfán, cladribina y fludarabina en secuencia temporal en LMA y SMD |
| [NCT01168219](https://clinicaltrials.gov/study/NCT01168219) | Fase 2 | Completado | 68 | Azacitidina añadida a acondicionamiento de intensidad reducida (busulfán, fludarabina, ATG) en SMD y LMA de pacientes mayores |
| [NCT06247917](https://clinicaltrials.gov/study/NCT06247917) | Fase 2 | Desconocido | 59 | FLU-BU-MEL como acondicionamiento en SMD, estudio de un solo brazo |
| [NCT01643668](https://clinicaltrials.gov/study/NCT01643668) | Fase 2 | Completado | 34 | Acondicionamiento de intensidad reducida con busulfán/clofarabina; estudio pequeño de un solo brazo |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31606445](https://pubmed.ncbi.nlm.nih.gov/31606445/) | 2020 | ECA (Fase 3) | The Lancet Haematology | Treosulfán más fludarabina frente a busulfán de intensidad reducida más fludarabina en pacientes mayores con LMA o SMD; diseño de no inferioridad |
| [42285355](https://pubmed.ncbi.nlm.nih.gov/42285355/) | 2026 | ECA (Fase 2) | Transplantation and Cellular Therapy | Dos esquemas de fraccionamiento de busulfán mieloablativo con fludarabina y cladribina en LMA o SMD |
| [36702138](https://pubmed.ncbi.nlm.nih.gov/36702138/) | 2023 | Ensayo Fase 3 aleatorizado | The Lancet Haematology | G-CSF + decitabina + BuCy frente a BuCy para reducir recaída en SMD o LMA secundaria |
| [35617104](https://pubmed.ncbi.nlm.nih.gov/35617104/) | 2022 | Análisis final de ensayo aleatorizado | American Journal of Hematology | Treosulfán frente a busulfán de intensidad reducida: mejores resultados en pacientes mayores con LMA/SMD |
| [33425740](https://pubmed.ncbi.nlm.nih.gov/33425740/) | 2020 | Revisión sistemática y metaanálisis | Frontiers in Oncology | Resultados a largo plazo de acondicionamientos con treosulfán frente a busulfán en SMD y LMA |
| [34692485](https://pubmed.ncbi.nlm.nih.gov/34692485/) | 2021 | Metaanálisis de ECA | Frontiers in Oncology | Acondicionamiento de intensidad reducida frente a mieloablativo en LMA y SMD |
| [40079242](https://pubmed.ncbi.nlm.nih.gov/40079242/) | 2025 | Revisión | American Journal of Hematology | Revisión contemporánea del trasplante alogénico en mielofibrosis y SMD |
| [34489555](https://pubmed.ncbi.nlm.nih.gov/34489555/) | 2021 | Análisis de registro (emparejado por puntaje de propensión) | Bone Marrow Transplantation | Flu/Bu4 frente a Bu/Cy como acondicionamiento mieloablativo en SMD |
| [35296446](https://pubmed.ncbi.nlm.nih.gov/35296446/) | 2022 | Análisis de registro (emparejado por puntaje de propensión) | Transplantation and Cellular Therapy | Flu/Bu4 mieloablativo frente a Flu/Bu2 de intensidad reducida en SMD |
| [38197938](https://pubmed.ncbi.nlm.nih.gov/38197938/) | 2024 | Cohorte (Fase 1) | Blood Advances | Mantenimiento profiláctico con venetoclax/azacitidina tras acondicionamiento Ven/FluBu2 en SMD/LMA de alto riesgo |

---

<!-- review:begin co-lt-20261225-busulfan-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Busulfan como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06079879](https://clinicaltrials.gov/study/NCT06079879) | A Study of Bomedemstat (IMG-7289/MK-3543) Compared to Best Available Therapy (BAT) in Participants With Essential Thrombocythemia and an Inadequate Re… | Phase 3 | Active Not Recruiting | 340 | Fundacion Colombiana de Cancerología Clinica Vida ( Site 1403) · Los Cobos Medical Center ( Site 1404) · IMAT S.A.S ( Site 1401) | 2023-12-31 – 2028-08-18 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-busulfan-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20152745 | ALSULFAN® | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | BUSULFAN | Vigente |
| 20158009 | BUSULFAN SOLUCIÓN INYECTABLE 60 MG/10 ML | SOLUCION INYECTABLE | BUSULFAN | Vigente |
| 20205961 | BUSLERA® | SOLUCION INYECTABLE | BUSULFAN | Vigente |
| 20254653 | BUSADVAN | SOLUCION INYECTABLE | BUSULFAN | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante bifuncional) |
| Riesgo de Mielosupresión | Alto (mieloablación es el efecto buscado en el acondicionamiento; se asocian neutropenia, trombocitopenia y anemia) |
| Clasificación de Emetogenicidad | Consultar el prospecto; no hay datos específicos en la información compilada |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, electrolitos; vigilancia de toxicidad pulmonar y hepática |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-busulfan-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Busulfan los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Titular del registro | AL PHARMA S.A.S | 1 |
| Titular del registro | HB HUMAN BIOSCIENCE S.A.S. | 1 |
| Titular del registro | BIOMEDICAL PHARMA S.A.S. | 1 |
| Titular del registro | ADVANCE SCIENTIFIC DE COLOMBIA S.A.S. | 1 |
| Descripción ATC | BUSULFAN | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-busulfan-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones en el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento TxGNN asocia busulfán con epilepsia, trombocitopenia, hiperglucemia, infecciones fúngicas e infecciones en general, dermatofitosis, deficiencia de potasio, hiperuricemia, neutropenia, agranulocitosis, anemia (incluida la macrocítica y la anemia de Fanconi) y fibrosis pulmonar (incluida la posinflamatoria). Deben verificarse contra el prospecto oficial.
- **Interacciones farmacológicas**: se identificaron 100 interacciones potenciales. Las principales son:
  - **Mayor**: metronidazol.
  - **Moderada**: aprepitant y miconazol.
  - **Menor**: levofloxacino.
  - Otras interacciones de nivel no clasificado incluyen anfotericina B, vancomicina, corticoides (prednisona, hidrocortisona, prednisolona, dexametasona), inhibidores de bomba de protones y antagonistas H2, antieméticos (ondansetrón, granisetrón, metoclopramida), manitol y morfina.
- **Riesgo de segunda neoplasia**: la literatura señala que la incidencia de neoplasias secundarias asociadas a busulfán es baja pero poco caracterizada (PMID 37856098).

No se dispone de advertencias del prospecto; consultar el prospecto para información de seguridad complementaria.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen al menos dos ensayos de Fase 3 completados que incluyen regímenes con busulfán en SMD (NCT00005866 y NCT00822393), además de ensayos de Fase 2/3 en curso y ECA publicados. La evidencia respalda su papel como agente de acondicionamiento previo al trasplante, no como terapia independiente.

<!-- review:begin co-lic-20261105-busulfan-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La evidencia respalda su papel como agente de acondicionamiento previo al trasplante, no como terapia independiente, y los cuatro registros colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-busulfan-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente un vacío bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar la situación regulatoria.
- Definir el contexto de uso (acondicionamiento para alo-TCMH en centros especializados) y un plan de monitoreo de toxicidad (mielosupresión, hepática, pulmonar y neurológica, incluido el riesgo de convulsiones).
- Revisar el manejo de las interacciones relevantes, en particular metronidazol, azoles y otros fármacos concomitantes del trasplante.

<!-- review:begin co-lic-20261125b-busulfan-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: ": reactivar o tramitar un nuevo registro sanitario vigente" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-busulfan-1 -->

---

### Otras Indicaciones Predichas (referencia breve)

- **Citopenia refractaria de la infancia** (L2, Proceed with Guardrails): subtipo pediátrico de SMD tratado con alo-TCMH; evidencia basada en protocolos de acondicionamiento mixtos.
- **Anemia aregenerativa/aplásica** (L1, Proceed with Guardrails): evidencia indirecta; en anemia aplásica grave los regímenes con ciclofosfamida siguen siendo el estándar y el busulfán se usa sobre todo en contextos de donante alternativo o refractarios.
- **SMD no clasificado** (L3, Research Question), **infección por VIH** (L3, Research Question; busulfán solo como acondicionamiento para terapia celular génica, sin acción antiviral): evidencia limitada.
- **Deleción parcial del brazo largo del cromosoma 5, anemia sideroblástica congénita grave, trastorno del neurodesarrollo con marcha atáxica, queratosis seborreica y síndrome de inmunodeficiencia adquirida felina** (L5, Hold): solo predicción computacional, sin evidencia ni vínculo mecanístico plausible.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros figuran como cancelados, por lo que actualmente no hay producto con registro vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y los cuatro registros colombianos están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: busulfan prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=086a715e-4958-4bb5-9ebd-86171e6b6203) |
| 2026-11-25 | Eliminado: «reactivar o tramitar un nuevo registro sanitario vigente» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

