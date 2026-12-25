---
layout: default
title: Ciprofloxacin
parent: Solo Predicción del Modelo (L5)
nav_order: 159
evidence_level: L5
indication_count: 9
monitor_inn: "Ciprofloxacin"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-23
description: "Ciprofloxacin: nueva indicación predicha, esclerodermia difusa (diffuse scleroderma) (nivel de evidencia L5). Indicación original: CIPROFLOXACINA"
---

# Ciprofloxacin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Ciprofloxacin: esclerodermia difusa (diffuse scleroderma)
{: .text-alpha }

## Resumen en Una Frase

Ciprofloxacino es un antibiótico de la clase de las fluoroquinolonas; en los datos del INVIMA figura en varias formas farmacéuticas, por ejemplo solución inyectable, tabletas y soluciones óticas y oftálmicas (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).
El modelo TxGNN predice que podría ser efectivo para **esclerodermia difusa (diffuse scleroderma)**, pero actualmente solo hay **2 publicaciones** relacionadas y **ningún ensayo clínico** registrado que respalde esta dirección.

<!-- review:begin co-lic-20261201p-ciprofloxacin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ciprofloxacino es un antibiótico de la clase de las fluoroquinolonas, con registros sanitarios vigentes en Colombia en forma de solución inyectable." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201p-ciprofloxacin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CIPROFLOXACINA |
| Nueva Indicación Predicha | esclerodermia difusa (diffuse scleroderma) |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ciprofloxacin (traducción no oficial): «El ciprofloxacino pertenece a la clase de agentes antibacterianos de las fluoroquinolonas. […] La acción bactericida del ciprofloxacino se debe a la inhibición de las enzimas topoisomerasa II (ADN girasa) y topoisomerasa IV (ambas topoisomerasas de tipo II), que son necesarias para la replicación, la transcripción, la reparación y la recombinación del ADN bacteriano.» Texto original en inglés: "Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07), versión del 2025-11-04; consultado el 2026-11-19). Según la información conocida, el ciprofloxacino es una fluoroquinolona con actividad antibacteriana, y mecanísticamente podría ser aplicable a la esclerodermia por dos vías posibles, ambas preliminares.

La primera es un posible efecto antifibrótico en la piel, explorado en una publicación de 2010 sobre pacientes con esclerodermia. La segunda es indirecta: el sobrecrecimiento bacteriano del intestino delgado es frecuente en la esclerosis sistémica, y un antibiótico podría ser útil en la afectación gastrointestinal.

Es importante ser prudente: el puntaje del modelo es muy alto, pero no está respaldado por evidencia clínica sólida. Ninguno de los estudios disponibles es un ensayo de fase 3 ni una evaluación concluyente de la enfermedad en su forma difusa. Por ello, el nivel de evidencia se establece en L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | Estudio clínico pequeño (ensayo controlado, doble ciego, aleatorizado según el resumen) | The Journal of Dermatology | Evalúa si el ciprofloxacino oral reduce la gravedad de la esclerodermia como agente antifibrótico en la piel; los datos disponibles son preliminares. |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | Estudio diagnóstico/observacional | British Journal of Rheumatology | En 24 pacientes con esclerosis sistémica y síntomas de malabsorción se investigó el sobrecrecimiento bacteriano del intestino delgado y el resultado del tratamiento. |

<!-- review:begin co-lt-20261225-ciprofloxacin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ciprofloxacin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00805558](https://clinicaltrials.gov/study/NCT00805558) | Comparison of Moxifloxacin With Ciprofloxacin/Metronidazole on Patients With Chronic Periodontitis | Phase 4 | Completed | 76 | Faculta Nacional de Salud Publica Universidad de Antioquia | 2009-02 – 2010-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ciprofloxacin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19900981 | OTOSEC | SOLUCION OTICA | CIPROFLOXACINA | Vigente |
| 19919130 | OTOSEC HC® | SOLUCION OTICA | HIDROCORTISONA Y ANTIINFECCIOSOS | Vigente |
| 19929589 | CIPROFLOXACINA 200 MG / 100 ML | SOLUCION INYECTABLE | CIPROFLOXACINA | Vigente |
| 19943525 | FIXAMICIN HC GOTAS OTICAS | SOLUCION OTICA | HIDROCORTISONA Y ANTIINFECCIOSOS | Vigente |
| 19945267 | CINEPRIDE® 500 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | CIPROFLOXACINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-ciprofloxacin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-ciprofloxacin-1 -->

<!-- review:begin co-lf-20261225-ciprofloxacin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ciprofloxacin los datos contienen 20 registro(s): 17 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OTICA | 4 |
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | TABLETA RECUBIERTA | 3 |
| Forma farmacéutica | SUSPENSION OFTALMICA | 2 |
| Forma farmacéutica | SUSPENSION OTICA | 2 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Forma farmacéutica | INYECTABLES | 1 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | PROCAPS S.A. | 2 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | COOPERATIVA NACIONAL DE DROGUISTAS DETALLISTAS - COOPIDROGAS | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | CIPROFLOXACINA | 11 |
| Descripción ATC | DEXAMETASONA Y ANTIINFECCIOSOS | 3 |
| Descripción ATC | HIDROCORTISONA Y ANTIINFECCIOSOS | 2 |
| Descripción ATC | BETAMETASONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ciprofloxacin-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se identificaron numerosas interacciones (100 en total). Entre las de nivel mayor figuran los corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona) y el bupropión. Entre las de nivel moderado figuran antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, albiglutida), famotidina, loperamida, alosetrón, aprepitant, ácido acetilsalicílico, balsalazida, bisacodilo, fosfato de calcio y budesonida.

Para advertencias y contraindicaciones formales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Aunque el puntaje del modelo es alto, la evidencia se limita a dos publicaciones preliminares, sin ensayos clínicos registrados, y no hay un estudio concluyente sobre la esclerodermia difusa. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Confirmar los resultados del estudio de 2010 sobre el efecto antifibrótico con un ensayo controlado de mayor tamaño
- Datos detallados del mecanismo de acción
- Información de seguridad del prospecto, en especial por los riesgos asociados a la clase en tendones, sistema nervioso periférico y ritmo cardíaco
- Evaluación de interacciones con corticosteroides, de uso frecuente en esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07) |
| 2026-11-24 | Eliminado: "La lista puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „registros vigentes en forma de solución inyectable“ → varias formas en los datos del INVIMA; estado en el Resumen rápido y la tabla | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

