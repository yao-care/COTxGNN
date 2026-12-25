---
layout: default
title: Phenylephrine
parent: Evidencia Moderada (L3-L4)
nav_order: 513
evidence_level: L3
indication_count: 2
last_modified_at: 2026-11-25
monitor_inn: "Phenylephrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
description: "Phenylephrine: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L3). Indicación original: PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS"
---

# Phenylephrine
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **2** 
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

## Phenylephrine: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

La fenilefrina figura en los datos del INVIMA en Colombia como componente de combinaciones para síntomas de resfriado (por ejemplo, paracetamol y fenilefrina) (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal**, con **0 ensayos clínicos** y **5 publicaciones** que actualmente respaldan esta dirección, todas de calidad limitada.

<!-- review:begin co-lic-20261105-phenylephrine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "La fenilefrina se comercializó en Colombia como componente de combinaciones para síntomas de resfriado (paracetamol y fenilefrina), con registros hoy cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Actualizado el 2026-12-01: se eliminaron cifras o estados fijos de los registros sanitarios; el estado actual está en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-phenylephrine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS; FENILEFRINA COMBINACIONES |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

---

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Phenylephrine (traducción no oficial): «El clorhidrato de fenilefrina es un agonista de los receptores adrenérgicos α-1.» Texto original en inglés: "Phenylephrine hydrochloride is an α-1 adrenergic receptor agonist." ([DailyMed: Biorphen (phenylephrine hydrochloride) prescribing information, Dr. Reddy's Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2f715e4e-b269-b935-d2c9-003cb29770be), versión del 2026-03-31; consultado el 2026-11-19). Sin embargo, los datos farmacológicos compilados muestran que la fenilefrina actúa sobre los receptores adrenérgicos alfa-1A, alfa-1B y alfa-1D. Es un agonista alfa-1 que produce vasoconstricción de la mucosa, y por eso se usa como descongestionante nasal.

La indicación original (combinaciones para síntomas de resfriado y gripe) ya incluye el alivio de la congestión nasal. Por ello, la enfermedad de la cavidad nasal es más una extensión del uso existente que un reposicionamiento novedoso. El puntaje alto del modelo (0.9997) es coherente con esta farmacología conocida.

La evidencia clínica disponible es limitada y, a juzgar por los títulos, de diseño no aleatorizado o poco claro. Incluye un informe de 2025 sobre un aerosol nasal con fenilefrina y un estudio de 2014 sobre agentes tópicos en cirugía endoscópica sinusal.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40899890](https://pubmed.ncbi.nlm.nih.gov/40899890/) | 2025 | Evaluación experimental y clínica | Vestnik otorinolaringologii | Evalúa la seguridad y eficacia del aerosol Polydexa con fenilefrina en rinosinusitis aguda; no hay datos previos de toxicidad |
| [37970776](https://pubmed.ncbi.nlm.nih.gov/37970776/) | 2023 | Revisión | Vestnik otorinolaringologii | Enfoque patogénico del tratamiento de enfermedades inflamatorias de la nariz y senos paranasales, buscando reducir hiperemia y edema de la mucosa |
| [37184554](https://pubmed.ncbi.nlm.nih.gov/37184554/) | 2023 | Artículo clínico | Vestnik otorinolaringologii | Estado endoscópico de la mucosa nasal tras terapia local antiinflamatoria y antibacteriana (Polydexa con fenilefrina) |
| [25133491](https://pubmed.ncbi.nlm.nih.gov/25133491/) | 2014 | ECA | PloS one | Ácido tranexámico tópico en cirugía endoscópica sinusal por rinosinusitis crónica; la fenilefrina sería un comparador o agente de fondo |
| [7378007](https://pubmed.ncbi.nlm.nih.gov/7378007/) | 1980 | Reporte de caso | Archives of ophthalmology | Toxicidad por cocaína intranasal y una reacción adicional a fenilefrina intranasal; relevancia solo indirecta |

---

<!-- review:begin co-lt-20261225-phenylephrine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Phenylephrine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02979405](https://clinicaltrials.gov/study/NCT02979405) | Effectiveness of Phenylefrine in Prevention of Hypotension During Spinal Anesthesia for Cesarean Delivery | Phase 4 | Completed | 140 | Clinic materno infaltil San Luis | 2017-01-17 – 2017-02-21 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-phenylephrine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19721 | PAX® CALIENTE NOCHE GRANULADO SABORA PANELA LIMÓN Y SABOR A LIMON | GRANULOS | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19906457 | DOLEX® CONTRA LOS SINTOMAS DE LA GRIPA TABLETAS. | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19907635 | ACIDRINEDJARABE. | JARABE | PSEUDOEFEDRINA COMBINACIONES | Vigente |
| 19909497 | CLARIGRIP® TABLETAS. | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 19914757 | ADOREM GRIPA TABLETAS | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-phenylephrine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Phenylephrine los datos contienen 20 registro(s): 15 vigente(s) y 2 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 4 |
| Forma farmacéutica | JARABE | 4 |
| Forma farmacéutica | CAPSULA DURA | 2 |
| Forma farmacéutica | SOLUCION OFTALMICA | 2 |
| Forma farmacéutica | GRANULOS | 1 |
| Forma farmacéutica | SUSPENSION OFTALMICA | 1 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | EUROFARMA COLOMBIAS.A.S | 1 |
| Titular del registro | HALEON COLOMBIA S.A.S | 1 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | BAYER S.A. | 1 |
| Titular del registro | GENFAR S.A | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | 8 |
| Descripción ATC | PSEUDOEFEDRINA COMBINACIONES | 1 |
| Descripción ATC | PREDNISOLONA Y MIDRI TICOS | 1 |
| Descripción ATC | IBUPROFEN COMBINACIONES | 1 |
| Descripción ATC | otros 4 valor(es) | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-phenylephrine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** hipertensión, insuficiencia hepática, enfermedad hepática, enfermedad renal, epilepsia, insomnio, EPOC, úlcera gástrica y péptica, porfiria, pancreatitis, enfermedad de la vesícula biliar, trombocitopenia, insuficiencia suprarrenal (enfermedad de Addison), hipotiroidismo, enfermedad inflamatoria intestinal, trastornos psicóticos y mentales, gastritis y dermatitis herpetiforme.
- **Interacciones farmacológicas:** los datos compilados solo muestran interacciones con receptores (alfa-1A, alfa-1B y alfa-1D), no con otros fármacos.
- **Riesgos del uso tópico:** el uso crónico puede causar congestión de rebote (rinitis medicamentosa), y la absorción sistémica puede elevar la presión arterial. El informe de 1980 sobre cocaína indica precaución en pacientes con enfermedad cardiovascular hipertensiva o con otros simpaticomiméticos.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La predicción coincide con la farmacología conocida de la fenilefrina como descongestionante nasal, por lo que es una extensión de un uso existente. Sin embargo, no hay ensayos registrados y la literatura es de diseño limitado.

<!-- review:begin co-lic-20261105-phenylephrine-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Sin embargo, no hay ensayos registrados, la literatura es de diseño limitado y los registros colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-phenylephrine-2 -->

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de INVIMA para obtener advertencias y contraindicaciones oficiales (brecha bloqueante)
- Obtener datos del mecanismo de acción desde DrugBank
- Ensayos clínicos controlados de fenilefrina en enfermedad nasal con desenlaces definidos
- Definir vía de administración (tópica nasal) y plan de monitoreo de presión arterial y de congestión de rebote
- Verificar la situación regulatoria actual en Colombia

<!-- review:begin co-lic-20261105-phenylephrine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la situación regulatoria actual en Colombia, dado que no hay registros vigentes" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-phenylephrine-3 -->

---

### Nota sobre otras predicciones

Las otras dos predicciones tienen evidencia más débil: **laringofaringitis aguda** (0.9997, L5, sin ensayos ni literatura; recomendación Hold) y **cefalea autonómica trigeminal** (0.9930, L4, solo estudios pupilométricos donde la fenilefrina se usa como sonda diagnóstica, sin evidencia terapéutica; pregunta de investigación).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Eliminado: "con registros hoy cancelados" | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Sin embargo, no hay ensayos registrados, la literatura es de…» → «Sin embargo, no hay ensayos registrados y la literatura es d…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Biorphen (phenylephrine hydrochloride) prescribing information, Dr. Reddy's Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2f715e4e-b269-b935-d2c9-003cb29770be) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

