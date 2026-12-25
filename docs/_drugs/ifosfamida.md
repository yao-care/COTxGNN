---
layout: default
title: Ifosfamida
parent: Solo Predicción del Modelo (L5)
nav_order: 435
evidence_level: L5
indication_count: 10
drugbank_id: DB01181
monitor_inn: "Ifosfamide"
predicted_indications: ["female breast carcinoma", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-12-22
description: "Ifosfamida: nueva indicación predicha, Carcinoma de mama femenino (female breast carcinoma) (nivel de evidencia L5). Indicación original: IFOSFAMIDA"
---

# Ifosfamida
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

## Ifosfamida: Carcinoma de mama femenino (female breast carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Ifosfamida es un agente alquilante que daña el ADN y se usa en quimioterapia oncológica.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino (female breast carcinoma)**,
con **6 ensayos clínicos** y **20 publicaciones** en los datos compilados para este informe, aunque ninguno es un ensayo de fase 3 sobre esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | IFOSFAMIDA |
| Nueva Indicación Predicha | Carcinoma de mama femenino (female breast carcinoma) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 4) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Ifosfamida es un profármaco alquilante. Es activado en el hígado por enzimas CYP450 (CYP3A4 y CYP2B6) a isofosforamida mostaza, que forma enlaces cruzados en el ADN e induce apoptosis en células tumorales en proliferación. Los datos compilados no incluyen una descripción formal del mecanismo de acción, por lo que esta explicación proviene del análisis mecanístico de la predicción.

El cáncer de mama avanzado o metastásico es, en muchos casos, sensible a la quimioterapia. Por ello, un agente citotóxico que daña el ADN tiene una justificación plausible. Es importante aclarar que se trata de un efecto de clase de los alquilantes y no de un mecanismo específico de mama.

La literatura describe actividad de ifosfamida como agente único en pacientes previamente tratadas (tasas de respuesta de 7 a 30 %, según una revisión) y en combinaciones con vinorelbina, mitoxantrona, etopósido o metotrexato/5-fluorouracilo. Se trata sobre todo de estudios de fase 2 pequeños y antiguos.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00026078](https://clinicaltrials.gov/study/NCT00026078) | Fase 2 | Desconocido | 42 | Docetaxel + ifosfamida como primera línea en cáncer de mama metastásico; brazo único |
| [NCT00002854](https://clinicaltrials.gov/study/NCT00002854) | Fase 1 | Completado | 33 | Ciclos secuenciales de dosis alta (cisplatino, ciclofosfamida, etopósido, ifosfamida, carboplatino, taxol) con trasplante de células madre; datos de seguridad y factibilidad |
| [NCT00012311](https://clinicaltrials.gov/study/NCT00012311) | Fase 2 | Desconocido | N/D | Quimioterapia de dosis alta multiciclo vs. convencional optimizada en cáncer de mama metastásico; la contribución de ifosfamida no se puede aislar |
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Fase 2 | Terminado | N/D | Topotecán, ifosfamida/mesna y etopósido (TIME) con rescate de células madre en cáncer de mama metastásico |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Fase 1/2 | Terminado | 12 | Samario-153 con doble trasplante autólogo en cáncer de mama estadio IV; ifosfamida, a lo sumo, como agente de fondo |
| [NCT00020722](https://clinicaltrials.gov/study/NCT00020722) | Fase 2 | Terminado | 7 | Células T activadas tras trasplante de células madre en cáncer de mama estadio IV; ifosfamida periférica |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8918497](https://pubmed.ncbi.nlm.nih.gov/8918497/) | 1996 | Estudio clínico fase 2 | J Clin Oncol | Ifosfamida + vinorelbina como primera línea en cáncer de mama metastásico: eficacia y toxicidad |
| [2112056](https://pubmed.ncbi.nlm.nih.gov/2112056/) | 1990 | Estudio clínico | Cancer Chemother Pharmacol | Ifosfamida/etopósido con uroprotección con mesna en 44 pacientes con cáncer de mama avanzado |
| [14586149](https://pubmed.ncbi.nlm.nih.gov/14586149/) | 2003 | Revisión | Oncology | Ifosfamida en cáncer de mama avanzado: respuestas de 7 a 30 % como agente único en pacientes pretratadas; mesna reduce la urotoxicidad |
| [8445421](https://pubmed.ncbi.nlm.nih.gov/8445421/) | 1993 | Fase 2 | J Clin Oncol | Ifosfamida + mitoxantrona como primera línea en cáncer de mama metastásico |
| [10602903](https://pubmed.ncbi.nlm.nih.gov/10602903/) | 1999 | Estudio prospectivo | Cancer Chemother Pharmacol | Ifosfamida + vinorelbina en cáncer de mama metastásico con antraciclinas previas |
| [2347057](https://pubmed.ncbi.nlm.nih.gov/2347057/) | 1990 | Estudio clínico | Cancer Chemother Pharmacol | Ifosfamida en lugar de ciclofosfamida en el esquema CMF, en 25 pacientes con enfermedad resistente |
| [1749582](https://pubmed.ncbi.nlm.nih.gov/1749582/) | 1991 | Estudio clínico | Oncology | Ifosfamida, metotrexato y 5-fluorouracilo en 51 pacientes con cáncer de mama avanzado muy pretratado |
| [9578055](https://pubmed.ncbi.nlm.nih.gov/9578055/) | 1998 | Fase 1/2 | Semin Oncol | Regímenes novedosos de dosis alta (ifosfamida/carboplatino/etopósido) en cáncer de mama de alto riesgo |
| [11138456](https://pubmed.ncbi.nlm.nih.gov/11138456/) | 2000 | Estudio farmacocinético | Cancer Chemother Pharmacol | Variación individual en el metabolismo de ifosfamida y daño al ADN en tumor y linfocitos de pacientes con cáncer de mama |

<!-- review:begin co-lt-20261225-ifosfamida-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ifosfamida como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01168791](https://clinicaltrials.gov/study/NCT01168791) | Study of Palifosfamide-tris in Combination With Doxorubicin in Patients With Front-line Metastatic Soft Tissue Sarcoma | Phase 3 | Terminated | 447 | Bogotá · Medellín · Montería | 2010-08-16 – 2013-03-13 |
| [NCT06230224](https://clinicaltrials.gov/study/NCT06230224) | A Trial to Learn How Effective and Safe Odronextamab is Compared to Standard of Care for Adult Participants With Previously Treated Aggressive B-cell… | Phase 3 | Active Not Recruiting | 216 | Hospital Pablo Tobon Uribe · Clinica Imbanaco | 2024-02-15 – 2028-05-29 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ifosfamida-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904033 | HOLOXAN INYECTABLE 1 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | IFOSFAMIDA | Vigente |
| 20062271 | IFOSFAMIDA 1 G | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | IFOSFAMIDA | Vigente |
| 20137603 | IFOSFAMIDA 1 G POLVO LIOFILIZADO PARA INYECCION | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | IFOSFAMIDA | Vigente |
| 31712 | HOLOXAN®2 G. | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | IFOSFAMIDA | Vigente |
| 19995176 | IFOSFAMIDA- POLVO LIOFILIZADO INYECTABLE | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | IFOSFAMIDA | Temp. no comerc - Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Hay 7 registros en total: 4 vigentes y comercializados, y 3 sin comercialización.

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante, análogo de ciclofosfamida) |
| Riesgo de Mielosupresión | Alto (la literatura lo describe como mielosupresor) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función renal (nefrotoxicidad documentada, incluida la tardía en niños), función hepática, uroanálisis (urotoxicidad) |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos; la literatura describe el uso de mesna como uroprotector |

<!-- review:begin co-lf-20261225-ifosfamida-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ifosfamida los datos contienen 7 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Titular del registro | BAXTER DEUTSCHLAND GMBH (BDG) | 2 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | KEMEX S.A | 1 |
| Descripción ATC | IFOSFAMIDA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ifosfamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Los datos compilados no incluyen advertencias, contraindicaciones ni interacciones farmacológicas del registro local.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen ensayos de fase 2 y estudios clínicos que evalúan ifosfamida, sola o en combinación, en cáncer de mama avanzado, pero son antiguos, pequeños y sin ensayos de fase 3 sobre esta enfermedad. La evidencia respalda continuar con cautela, no una adopción directa.

**Para avanzar se necesita:**
- Obtener del prospecto de INVIMA las advertencias y contraindicaciones, hoy sin datos.
- Completar los datos del mecanismo de acción desde una fuente farmacológica oficial.
- Revisar guías clínicas actuales para definir el lugar de ifosfamida frente a los esquemas estándar de cáncer de mama.
- Definir un plan de monitoreo hematológico, renal y urinario, con uroprotección con mesna.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

