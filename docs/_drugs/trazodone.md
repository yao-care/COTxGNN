---
layout: default
title: Trazodone
parent: Evidencia Moderada (L3-L4)
nav_order: 641
evidence_level: L3
indication_count: 9
last_modified_at: 2026-11-25
description: "Trazodone: nueva indicación predicha, Trastorno obsesivo-compulsivo (nivel de evidencia L3). Indicación original: TRAZODONA"
monitor_inn: "trazodone"
predicted_indications: ["obsessive-compulsive disorder", "paranoid personality disorder", "schizoid personality disorder", "schizotypal personality disorder", "histrionic personality disorder (disease)", "benign paroxysmal torticollis of infancy", "agoraphobia", "phobic disorder", "Ohdo syndrome and variants"]
---

# Trazodone
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **9** 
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

## Trazodona: De Antidepresivo (Registro Sanitario "TRAZODONA") a Trastorno Obsesivo-Compulsivo
{: .text-alpha }

## Resumen en Una Frase

Trazodona es un antidepresivo que figura en Colombia. Según los datos compilados, su indicación original solo aparece registrada como "TRAZODONA", sin texto clínico detallado.
El modelo TxGNN predice que podría ser efectivo para el **trastorno obsesivo-compulsivo (TOC)**, con **0 ensayos clínicos registrados** y **20 publicaciones** de calidad heterogénea (en su mayoría antiguas y de pequeña escala) que respaldan esta dirección.

<!-- review:begin co-lic-20261105-trazodone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Trazodona es un antidepresivo que figura en Colombia con registros sanitarios que hoy están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trazodone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TRAZODONA (el registro no detalla una indicación clínica específica; el uso reconocido de trazodona es el trastorno depresivo mayor) |
| Nueva Indicación Predicha | Trastorno obsesivo-compulsivo |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 9) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trazodone (traducción no oficial): «El mecanismo de la acción antidepresiva de la trazodona no se comprende por completo, pero se cree que está relacionado con su potenciación de la actividad serotoninérgica en el SNC. La trazodona es a la vez un inhibidor selectivo de la recaptación de serotonina (ISRS) y un antagonista del receptor 5HT2, y se desconoce el resultado neto de esta acción sobre la transmisión serotoninérgica y su papel en el efecto antidepresivo de la trazodona.» Texto original en inglés: "The mechanism of trazodone’s antidepressant action is not fully understood, but is thought to be related to its enhancement of serotonergic activity in the CNS. Trazodone is both a selective serotonin reuptake inhibitor (SSRI) and a 5HT2 receptor antagonist and the net result of this action on serotonergic transmission and its role in trazodone’s antidepressant effect is unknown." ([DailyMed: trazodone hydrochloride prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e861818-6e7b-fe6d-e063-6294a90a7768), versión del 2026-11-13; consultado el 2026-11-19). Según la literatura revisada, trazodona es un antagonista y recaptador de serotonina (antagonismo 5-HT2A/2C y débil inhibición del transportador SERT). Su metabolito activo, la m-clorofenilpiperazina (m-CPP), actúa sobre vías serotoninérgicas.

La serotonina tiene un papel central en la fisiopatología del TOC, y los inhibidores de la recaptación de serotonina son el tratamiento farmacológico de referencia. Por ello, la predicción es biológicamente plausible: un fármaco con actividad serotoninérgica, usado en depresión, podría aplicarse a un trastorno que responde a esa misma vía.

Sin embargo, el panorama clínico es mixto. Existen estudios pequeños en TOC resistente a clomipramina y un estudio doble ciego controlado con placebo (1992), pero no muestran un efecto positivo consistente. Además, se ha descrito que el metabolito m-CPP puede empeorar síntomas obsesivo-compulsivos en algunos estudios de provocación, lo que debilita el argumento mecanístico.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se priorizan los ensayos controlados aleatorizados (ECA), luego las revisiones y después los reportes de caso.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1629380](https://pubmed.ncbi.nlm.nih.gov/1629380/) | 1992 | ECA | J Clin Psychopharmacol | Estudio doble ciego controlado con placebo de trazodona en TOC; el resumen disponible no permite confirmar un resultado positivo |
| [2119885](https://pubmed.ncbi.nlm.nih.gov/2119885/) | 1990 | Serie de casos / abierto | Clin Neuropharmacol | 9 pacientes con TOC resistente a clomipramina: mejoría leve y significativa en el grupo; 3 respondieron muy favorablemente, con recaída al retirar y mejoría al reintroducir |
| [3501130](https://pubmed.ncbi.nlm.nih.gov/3501130/) | 1987 | Cohorte / abierto | Psychopathology | La respuesta a trazodona se correlacionó con cambios en el metabolismo de glucosa en los núcleos caudados (PET) |
| [3571943](https://pubmed.ncbi.nlm.nih.gov/3571943/) | 1986 | Piloto abierto | Int Clin Psychopharmacol | Trazodona más triptófano en 11 pacientes: beneficio marginal y mala tolerancia en varios |
| [26088119](https://pubmed.ncbi.nlm.nih.gov/26088119/) | 2015 | Revisión | Curr Pharm Des | Revisión del uso fuera de indicación de trazodona, incluido el TOC, con sus beneficios y riesgos |
| [27744763](https://pubmed.ncbi.nlm.nih.gov/27744763/) | 2017 | Revisión | Postgrad Med | Revisión del uso de trazodona en condiciones psiquiátricas y médicas |
| [8993077](https://pubmed.ncbi.nlm.nih.gov/8993077/) | 1996 | Revisión | Psychopharmacol Bull | Monoterapia y politerapia en TOC; destaca la respuesta exclusiva a inhibidores de la recaptación de serotonina |
| [8434675](https://pubmed.ncbi.nlm.nih.gov/8434675/) | 1993 | Serie de casos | Am J Psychiatry | Trazodona en TOC y tricotilomanía |
| [6703152](https://pubmed.ncbi.nlm.nih.gov/6703152/) | 1984 | Reporte de caso | Am J Psychiatry | Reporte sobre TOC y trazodona |
| [29343875](https://pubmed.ncbi.nlm.nih.gov/29343875/) | 2017 | Reporte de caso | Riv Psichiatr | Trazodona de liberación prolongada en comorbilidad de trastorno bipolar II y TOC |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 17135 | TRAZODONA 50 MG TABLETAS | TABLETA | TRAZODONA | Vigente |
| 19903033 | TRITTICO A.C 150 | TABLETA DE LIBERACION PROLONGADA | TRAZODONA | Vigente |
| 19941742 | TRAZODONA CLORHIDRATO 50MG TABLETAS | TABLETA | TRAZODONA | Vigente |
| 19960669 | TRAZODONA HCI 50 MG | TABLETA RECUBIERTA | TRAZODONA | Vigente |
| 19988272 | TRAZODONA CLORHIDRATO50 MG TABLETA | TABLETA RECUBIERTA | TRAZODONA | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-trazodone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trazodone los datos contienen 11 registro(s): 9 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 5 |
| Forma farmacéutica | TABLETA | 3 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | GENFAR S.A | 1 |
| Titular del registro | AZIENDE CHIMICHE RIUNITE ANGELLINI FRANCESCO A.C.R.A.F. S.P.A | 1 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | LABORATORIOS RICHMOND COLOMBIA S.A.S. | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | TRAZODONA | 9 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 9 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trazodone-1 -->

## Consideraciones de Seguridad

- **Posibles contraindicaciones o enfermedades de riesgo (según el grafo de conocimiento, no según el prospecto):** atrofia multisistémica, síndrome de taquicardia ortostática postural, hipotensión ortostática, síndrome de QT largo (incluido el familiar), torsades de pointes, deficiencia de potasio, hiperplasia prostática benigna, trastornos de la coagulación, enfermedad cardíaca y cardiovascular, priapismo, síndrome de secreción inapropiada de ADH y síndrome nefrogénico de antidiuresis inapropiada.
- **Interacciones farmacológicas:** se identificaron 258 interacciones. Entre las de nivel **Mayor** figuran bupropión, lorcaserina, dolasetrón, palonosetrón, cisaprida, dexfenfluramina y fenfluramina (varias relacionadas con prolongación del QT o síndrome serotoninérgico). Entre las de nivel **Moderado** figuran famotidina, loperamida, aprepitant, morfina, claritromicina, bisacodilo, dronabinol y eliglustat, entre otras.

Las advertencias y contraindicaciones del prospecto de INVIMA no están disponibles en los datos compilados; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La plausibilidad serotoninérgica es razonable, pero la evidencia clínica es antigua, de pequeña escala y sin resultados consistentes (nivel L3). No hay ensayos registrados, y el metabolito m-CPP podría agravar síntomas del TOC. Además, la falta de información del prospecto impide completar el tamizaje de seguridad.

<!-- review:begin co-lic-20261105-trazodone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros sanitarios vigentes en Colombia, y la falta de información del prospecto impide completar el tamizaje de seguridad." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trazodone-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad.
- Confirmar el diseño, el tamaño muestral y los resultados del estudio doble ciego de 1992 (PMID 1629380).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la evidencia más reciente frente a los inhibidores selectivos de la recaptación de serotonina, que son el tratamiento de referencia.
- Evaluar el riesgo cardiovascular y de prolongación del QT en la población con TOC, dadas las contraindicaciones señaladas por el grafo y las interacciones mayores.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-trazodone-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, ya que los dos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trazodone-3 -->

---

**Nota sobre otras indicaciones predichas:** agorafobia, trastorno distímico y trastorno fóbico tienen evidencia L3 (estudios pequeños y antiguos). Los trastornos de personalidad paranoide, esquizoide, esquizotípico e histriónico, la tortícolis paroxística benigna de la infancia y el síndrome de Ohdo tienen evidencia L4-L5, es decir, solo predicción del modelo o evidencia indirecta, y se recomienda mantenerlos en espera (Hold).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "con registros sanitarios que hoy están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros sanitarios vigentes en Colombia, y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los dos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: trazodone hydrochloride prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e861818-6e7b-fe6d-e063-6294a90a7768) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 9 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

