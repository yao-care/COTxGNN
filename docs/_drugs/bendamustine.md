---
layout: default
title: Bendamustine
parent: Evidencia Alta (L1-L2)
nav_order: 98
evidence_level: L1
indication_count: 10
last_modified_at: 2026-12-23
description: "Bendamustine: nueva indicación predicha, Linfoma de células del manto (nivel de evidencia L1). Indicación original: BENDAMUSTINE"
monitor_inn: "Bendamustine"
predicted_indications: ["mantle cell lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Hodgkins lymphoma", "small intestinal Burkitt lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "MALT lymphoma", "relapsing-remitting multiple sclerosis"]
---

# Bendamustine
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

## Bendamustina: De Indicación Original No Especificada a Linfoma de Células del Manto
{: .text-alpha }

## Resumen en Una Frase

Bendamustina es un agente alquilante citotóxico que cuenta con registros sanitarios en Colombia, cuyo texto de indicación aprobada solo menciona el nombre del fármaco, sin detallar una enfermedad específica.
El modelo TxGNN predice que podría ser efectivo para **Linfoma de Células del Manto**,
con **44 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección.

<!-- review:begin co-lic-20261105-bendamustine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Bendamustina es un agente alquilante citotóxico que cuenta con un registro sanitario en Colombia (actualmente cancelado), cuyo texto de indicación aprobada solo menciona el nombre del fármaco, sin detallar una enfermedad específica." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-bendamustine-1 -->

<!-- review:begin co-lic-20261112-bendamustine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "que cuenta con un registro sanitario en Colombia, cuyo" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-bendamustine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | BENDAMUSTINE (el registro no detalla una enfermedad específica) |
| Nueva Indicación Predicha | Linfoma de células del manto |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 18) |
| Número de Registros Sanitarios | 18 (vigentes: 11) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Bendamustine (traducción no oficial): «La bendamustina es un derivado bifuncional de la mecloretamina que contiene un anillo de bencimidazol de tipo purínico. La mecloretamina y sus derivados forman grupos alquilo electrofílicos. Estos grupos forman enlaces covalentes con fracciones nucleofílicas ricas en electrones, lo que da lugar a entrecruzamientos entre las cadenas del ADN.» Texto original en inglés: "Bendamustine is a bifunctional mechlorethamine derivative containing a purine-like benzimidazole ring. Mechlorethamine and its derivatives form electrophilic alkyl groups. These groups form covalent bonds with electron-rich nucleophilic moieties, resulting in interstrand DNA crosslinks." ([DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f), versión del 2026-10-28; consultado el 2026-11-19). Según la información conocida, la bendamustina es un agente alquilante con una estructura similar a la de los análogos de purinas: provoca entrecruzamiento del ADN y roturas de cadena, con actividad tanto en células en división como en células quiescentes.

Este mecanismo es coherente con su actividad en neoplasias de células B como el linfoma de células del manto (LCM). La combinación de bendamustina con rituximab (BR) es un esquema base establecido en LCM, y los programas de fase 3 más recientes la combinan con inhibidores de BTK (ibrutinib, acalabrutinib, orelabrutinib, zanubrutinib).

Cabe señalar que el registro colombiano no especifica la indicación original, por lo que no es posible establecer una relación formal entre ésta y la nueva indicación. La razonabilidad de la predicción se apoya en el mecanismo y en la evidencia clínica con regímenes basados en bendamustina.

## Evidencia de Ensayos Clínicos

Se listan los ensayos más relevantes (de un total de 44 identificados para esta indicación):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00991211](https://clinicaltrials.gov/study/NCT00991211) | Fase 3 | Completado | 549 | Bendamustina + rituximab vs. CHOP + rituximab en primera línea de linfomas indolentes y LCM (no inferioridad en supervivencia libre de progresión) |
| [NCT00877006](https://clinicaltrials.gov/study/NCT00877006) | Fase 3 | Completado | 447 | Estudio BRIGHT: BR vs. R-CVP/R-CHOP en linfoma no Hodgkin indolente o LCM sin tratamiento previo |
| [NCT01776840](https://clinicaltrials.gov/study/NCT01776840) | Fase 3 | Completado | 523 | Ibrutinib + BR vs. placebo + BR en LCM recién diagnosticado (≥65 años) |
| [NCT02972840](https://clinicaltrials.gov/study/NCT02972840) | Fase 3 | Activo, sin reclutar | 635 | Acalabrutinib + BR vs. placebo + BR en LCM sin tratamiento previo |
| [NCT06363994](https://clinicaltrials.gov/study/NCT06363994) | Fase 3 | Reclutando | 476 | Orelabrutinib + BR vs. BR en LCM sin tratamiento previo; resultados aún no disponibles |
| [NCT06084936](https://clinicaltrials.gov/study/NCT06084936) | Fase 3 | Reclutando | 182 | Glofitamab vs. elección del investigador (BR o R-lenalidomida) en LCM en recaída/refractario |
| [NCT00891839](https://clinicaltrials.gov/study/NCT00891839) | Fase 2 | Completado | 45 | Bendamustina + rituximab en LCM en recaída/refractario |
| [NCT04115631](https://clinicaltrials.gov/study/NCT04115631) | Fase 2 | Activo, sin reclutar | 360 | Tres esquemas con BR, citarabina y acalabrutinib en LCM sin tratamiento previo (≤70 años) |
| [NCT03834688](https://clinicaltrials.gov/study/NCT03834688) | Fase 2 | Completado | 33 | Venetoclax + BR en LCM sin tratamiento previo, mayores de 60 años |
| [NCT00740415](https://clinicaltrials.gov/study/NCT00740415) | Fase 2 | Completado | 39 | Bortezomib con quimioinmunoterapia en primera línea de LCM en pacientes mayores (n pequeño) |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [23433739](https://pubmed.ncbi.nlm.nih.gov/23433739/) | 2013 | ECA | Lancet | BR frente a R-CHOP en primera línea de linfomas indolentes y LCM: ensayo de fase 3 de no inferioridad |
| [35657079](https://pubmed.ncbi.nlm.nih.gov/35657079/) | 2022 | ECA | N Engl J Med | Ibrutinib añadido a BR y seguido de mantenimiento con rituximab en LCM sin tratamiento previo en pacientes mayores |
| [40311141](https://pubmed.ncbi.nlm.nih.gov/40311141/) | 2025 | ECA | J Clin Oncol | Acalabrutinib + BR en LCM sin tratamiento previo; busca mejorar resultados con menor toxicidad que ibrutinib |
| [41052510](https://pubmed.ncbi.nlm.nih.gov/41052510/) | 2025 | ECA | Lancet | ENRICH: ibrutinib + rituximab vs. inmunoquimioterapia (R-CHOP o BR) en LCM, ≥60 años |
| [32985902](https://pubmed.ncbi.nlm.nih.gov/32985902/) | 2021 | ECA (protocolo) | Future Oncol | Fase 3 de zanubrutinib + rituximab vs. BR en LCM sin tratamiento previo y no candidatos a trasplante |
| [24591201](https://pubmed.ncbi.nlm.nih.gov/24591201/) | 2014 | ECA | Blood | Estudio BRIGHT: BR frente a R-CHOP/R-CVP en linfoma no Hodgkin indolente o LCM |
| [30811293](https://pubmed.ncbi.nlm.nih.gov/30811293/) | 2019 | Fase 2/seguimiento | J Clin Oncol | Seguimiento a 5 años del estudio BRIGHT |
| [32126141](https://pubmed.ncbi.nlm.nih.gov/32126141/) | 2020 | Fase 2 | Blood Adv | Inducción con rituximab/bendamustina y rituximab/citarabina en LCM elegible para trasplante |
| [40975105](https://pubmed.ncbi.nlm.nih.gov/40975105/) | 2025 | Fase 2 | Lancet Haematol | R-BAC seguido de venetoclax en pacientes mayores con LCM de alto riesgo |
| [41132246](https://pubmed.ncbi.nlm.nih.gov/41132246/) | 2025 | Guía | HemaSphere | Guías EHA-EU MCL Network para el diagnóstico y tratamiento del LCM |

<!-- review:begin co-lt-20261225-bendamustine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Bendamustine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01724021](https://clinicaltrials.gov/study/NCT01724021) | A Study of Participant Preference With Subcutaneous Versus Intravenous MabThera/Rituxan in Participants With CD20+ Diffuse Large B-Cell Lymphoma or CD… | Phase 3 | Completed | 743 | Montería | 2012-12 – 2015-01 |
| [NCT01611090](https://clinicaltrials.gov/study/NCT01611090) | A Study of Ibrutinib in Combination With Bendamustine and Rituximab in Patients With Relapsed or Refractory Chronic Lymphocytic Leukemia or Small Lymp… | Phase 3 | Completed | 578 | Bogotá · Floridablanca | 2012-09-19 – 2019-01-23 |
| [NCT05624554](https://clinicaltrials.gov/study/NCT05624554) | A Study of Nemtabrutinib vs Chemoimmunotherapy for Participants With Previously Untreated Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma (CLL… | Phase 3 | Active Not Recruiting | 300 | Clini Salud ( Site 1700) · Fundacion Colombiana de Cancerología Clinica Vida ( Site 1707) · Sociedad De Oncologia Y Hematologia Del Cesar-Oncology ( Site 1704) y 1 centro(s) más | 2023-03-16 – 2031-03-17 |
| [NCT05139017](https://clinicaltrials.gov/study/NCT05139017) | A Study of Zilovertamab Vedotin (MK-2140) in Combination With Standard of Care in Participants With Relapsed or Refractory Diffuse Large B-Cell Lympho… | Phase 2/3 | Recruiting | 290 | Hospital Pablo Tobon Uribe ( Site 0804) · FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 0801) · Instituto Médico de Alta Tecnologia S.A.S ( Site 0803) y 2 centro(s) más | 2022-01-14 – 2027-09-24 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-bendamustine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20135863 | BESUMID PARA INYECCIÓN 100 MG. | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | BENDAMUSTINE | Vigente |
| 20137452 | LEUKUSTIM® 100 MG POLVO LIOFILIZADO | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | BENDAMUSTINE | Vigente |
| 20147385 | BENDAL® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | BENDAMUSTINE | Vigente |
| 20152258 | BENDAMUSTINA CLORHIDRATO PARA INYECCION 25 MG/VIAL | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | BENDAMUSTINE | Vigente |
| 20152514 | BENDAMUSTINA CLORHIDRATO PARA INYECCION 100 MG/ VIAL | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | BENDAMUSTINE | Vigente |

Se muestran 5 de 18 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante) |
| Riesgo de Mielosupresión | Alto: el grafo de conocimiento asocia el fármaco con contraindicación en trombocitopenia, neutropenia, agranulocitosis y anemia. Consultar las advertencias del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

<!-- review:begin co-lf-20261225-bendamustine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Bendamustine los datos contienen 18 registro(s): 11 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 9 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Forma farmacéutica | POLVO LIOFILIZADO | 1 |
| Titular del registro | HETERO LABS LIMITED | 1 |
| Titular del registro | XINETIX PHARMA S.A.S. | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Titular del registro | MYLANLABORATORIES LIMITED | 1 |
| Titular del registro | MYLAN LABORATORIES LTD | 1 |
| Titular del registro | LABORATORIO KEMEX S.A | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | BENDAMUSTINE | 11 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 11 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-bendamustine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones / condiciones de riesgo (según el grafo de conocimiento TxGNN, no texto de prospecto)**: insuficiencia hepática, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, anemia y anemia macrocítica.
- **Interacciones farmacológicas** (100 interacciones registradas; se destacan las de mayor gravedad):
  - **Mayor**: deferiprona, samario (153Sm) lexidronam.
  - **Moderada** (ejemplos): omeprazol, esomeprazol, cimetidina, cafeína, deferasirox, ticlopidina, mercaptopurina, cloranfenicol, roflumilast, osilodrostat, ácido obeticólico, palifermina, albendazol, primaquina.

Para advertencias y contraindicaciones formales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen múltiples ensayos de fase 3 completados (incluidos NCT00991211 y NCT00877006) y varias publicaciones en ECA que respaldan el uso de bendamustina más rituximab en LCM, por lo que el nivel de evidencia es L1. Sin embargo, faltan datos de seguridad del prospecto, y el perfil hematológico es de alto riesgo, por lo que se requieren salvaguardas.

<!-- review:begin co-lic-20261105-bendamustine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, el único registro sanitario colombiano está cancelado, faltan datos de seguridad del prospecto, y el perfil hematológico es de alto riesgo, por lo que se requieren salvaguardas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-bendamustine-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente no disponible.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir un plan de monitoreo hematológico, hepático y renal, y manejo de interacciones (en especial deferiprona y samario).
- Verificar si la indicación de LCM está cubierta en un registro vigente o requiere una nueva solicitud ante INVIMA.

<!-- review:begin co-lic-20261105-bendamustine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria: el registro 20154170 está cancelado y no hay registro vigente en Colombia. / Definir un plan de monitoreo hematológico, hepático y renal, y manejo de interacciones (en especial deferiprona y samario)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-bendamustine-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "(actualmente cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario colombiano está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria: el registro 20154170 está cancelado y no hay registro vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 11 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

