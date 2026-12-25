---
layout: default
title: Dacarbazine
parent: Solo Predicción del Modelo (L5)
nav_order: 190
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Dacarbazine"
predicted_indications: ["upper aerodigestive tract neoplasm"]
description: "Dacarbazine: nueva indicación predicha, Neoplasia del tracto aerodigestivo superior (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo indica \"Dacarb"
---

# Dacarbazine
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

## Dacarbazina: De Indicación No Especificada (Registro INVIMA) a Neoplasia del Tracto Aerodigestivo Superior
{: .text-alpha }

## Resumen en Una Frase

Dacarbazina es un agente alquilante citotóxico cuyos registros sanitarios en Colombia figuran solo con el nombre del principio activo, sin una indicación detallada.
El modelo TxGNN predice que podría ser efectivo para **neoplasia del tracto aerodigestivo superior**,
pero actualmente no hay ensayos clínicos registrados y la literatura recuperada es **indirecta** (20 publicaciones, ninguna con evidencia directa en esta población).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "Dacarbazina") |
| Nueva Indicación Predicha | Neoplasia del tracto aerodigestivo superior |
| Puntaje de Predicción TxGNN | 0.9926 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Dacarbazine es (traducción no oficial): «Inhibidor del ADN». Texto original en inglés: "DNA inhibitor" ([ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, dacarbazina es un agente alquilante: un profármaco que se activa a MTIC y metila el ADN. Su eficacia está establecida en melanoma y linfoma de Hodgkin (esquema ABVD), y hay reportes en tumores neuroendocrinos como el carcinoma medular de tiroides y el paraganglioma.

La relación con la nueva indicación es **indirecta y dependiente de la histología**. La literatura recuperada describe tumores sensibles a dacarbazina que pueden surgir o comprometer la cabeza y el cuello: melanoma mucoso, linfoma de Hodgkin de cabeza y cuello y paraganglioma de cabeza y cuello. No hay evidencia de un efecto directo sobre el carcinoma escamocelular, el cáncer dominante del tracto aerodigestivo superior.

El puntaje de 0.9926 es solo una predicción computacional y no está respaldado por ningún ensayo en esta indicación. Debe interpretarse con cautela.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se priorizan los estudios más relevantes; ninguno evalúa directamente dacarbazina en neoplasia del tracto aerodigestivo superior.

<!-- review:begin co-lic-20261105-dacarbazine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los seis registros sanitarios están cancelados; actualmente no hay productos vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dacarbazine-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41481311](https://pubmed.ncbi.nlm.nih.gov/41481311/) | 2026 | ECA Fase 3 | JAMA Oncol | Toripalimab vs dacarbazina como primera línea en melanoma acral avanzado (dacarbazina como comparador; población no aerodigestiva) |
| [31621203](https://pubmed.ncbi.nlm.nih.gov/31621203/) | 2019 | Observacional prospectivo | Cancer Med | Radioterapia con iones de carbono más quimioterapia DAV (dacarbazina, nimustina, vincristina) en melanoma mucoso de cabeza y cuello, 21 pacientes |
| [7826911](https://pubmed.ncbi.nlm.nih.gov/7826911/) | 1994 | Serie de casos | Ann Oncol | Dacarbazina más 5-fluorouracilo en carcinoma medular de tiroides avanzado |
| [20564093](https://pubmed.ncbi.nlm.nih.gov/20564093/) | 2010 | Cohorte retrospectiva | Cancer | Características y desenlaces del linfoma de Hodgkin en sitios ganglionares y extraganglionares de cabeza y cuello |
| [34654328](https://pubmed.ncbi.nlm.nih.gov/34654328/) | 2024 | Cohorte | Ear Nose Throat J | Paragangliomas malignos de cabeza y cuello: experiencia de una sola institución (6 pacientes) |
| [11815960](https://pubmed.ncbi.nlm.nih.gov/11815960/) | 2002 | Preclínico | Cancer | Combinación de radioinmunoterapia y quimioterapia en xenoinjertos de carcinoma medular de tiroides; dacarbazina mostró la mayor actividad individual |
| [20627492](https://pubmed.ncbi.nlm.nih.gov/20627492/) | 2010 | Revisión | Clin Oncol | Revisión sobre carcinoma medular de tiroides |
| [12113649](https://pubmed.ncbi.nlm.nih.gov/12113649/) | 2002 | Revisión | Am J Clin Dermatol | Conceptos actuales en el manejo del melanoma |
| [20138008](https://pubmed.ncbi.nlm.nih.gov/20138008/) | 2010 | Revisión | Transfus Apher Sci | Linfoma de Hodgkin asociado a VIH, con frecuente compromiso extraganglionar de cabeza y cuello |
| [12845209](https://pubmed.ncbi.nlm.nih.gov/12845209/) | 2003 | Serie de casos | Onkologie | Metástasis mucosas de melanoma maligno (esófago, estómago, vejiga y amígdala palatina) |

---

<!-- review:begin co-lt-20261225-dacarbazine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Dacarbazine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03407144](https://clinicaltrials.gov/study/NCT03407144) | Safety and Efficacy of Pembrolizumab (MK-3475) in Children and Young Adults With Classical Hodgkin Lymphoma (MK-3475-667/KEYNOTE-667) | Phase 2 | Active Not Recruiting | 340 | Hospital Pablo Tobon Uribe-Hematology ( Site 0565) · Organizacion Clinica Bonnadona-Prevenir S.A.S. ( Site 0529) · Instituto Nacional De Cancerologia ( Site 0566) y 1 centro(s) más | 2018-04-09 – 2027-02-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-dacarbazine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19961319 | DACARBAZINA 200 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | DACARBAZINA | Vigente |
| 20083480 | DACARBAZINA 200 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | DACARBAZINA | Vigente |
| 20211561 | NEGORIX ® 200MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | DACARBAZINA | Vigente |
| 20080268 | CARBAVEN 200 | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | DACARBAZINA | Temp. no comerc - Vigente |
| 20194844 | TREXTECH® 200 MG POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCIÓN INYECTABLE | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | DACARBAZINA | Temp. no comerc - Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante) |
| Riesgo de Mielosupresión | Alto: los antecedentes de leucopenia, trombocitopenia y anemia figuran entre las contraindicaciones del grafo de conocimiento |
| Clasificación de Emetogenicidad | Alta (según la categoría general del fármaco) |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-dacarbazine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dacarbazine los datos contienen 6 registro(s): 3 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 3 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | LABORATORIO KEMEX S.A | 1 |
| Titular del registro | KOREA UNITED PHARM. INC. | 1 |
| Descripción ATC | DACARBAZINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dacarbazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones relacionadas (grafo de conocimiento TxGNN, no texto de prospecto)**: enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, anemia (incluida la macrocítica), leucopenia, trombosis de la vena hepática y síndrome de Budd-Chiari.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones. Las clasificadas son naltrexona (moderada) y levofloxacino (menor). Otras, como pantoprazol, morfina, metformina, omeprazol, palonosetrón, prednisona, simvastatina, aprepitant y ondansetrón, no tienen nivel de gravedad definido.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L4), sin ensayos clínicos y con literatura indirecta, centrada en melanoma, linfoma de Hodgkin y tumores neuroendocrinos. El carcinoma escamocelular, que predomina en esta región, no está respaldado. Además, falta información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-dacarbazine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros vigentes en Colombia y falta información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dacarbazine-2 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones (brecha bloqueante para el tamizaje de seguridad).
- Completar el mecanismo de acción desde DrugBank.
- Definir las histologías específicas del tracto aerodigestivo superior donde dacarbazina podría ser relevante (p. ej., melanoma mucoso).
- Buscar estudios clínicos directos en esta población.
- Aclarar la viabilidad regulatoria y comercial, dado que el medicamento está comercializado y cuenta con 3 licencias vigentes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los seis registros sanitarios están cancelados; actualmente no hay productos vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 6 → 4 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

