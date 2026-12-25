---
layout: default
title: Propofol
parent: Evidencia Alta (L1-L2)
nav_order: 539
evidence_level: L1
indication_count: 5
last_modified_at: 2026-11-25
description: "Propofol: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L1). Indicación original: Propofol"
monitor_inn: "PROPOFOL"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Propofol
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **5** 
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

## Propofol: De Indicación Original (Anestésico General) a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Propofol es un anestésico intravenoso general que actúa sobre los receptores GABA-A, registrado en Colombia en emulsión inyectable.
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**,
con **3 ensayos clínicos** y **19 publicaciones** que actualmente respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Propofol (el registro INVIMA solo indica el nombre del principio activo, sin texto de indicación detallado) |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9969 |
| Nivel de Evidencia | L1 (a verificar, ver nota abajo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 13 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 13) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Propofol es un modulador alostérico positivo del receptor GABA-A. Los datos compilados para este informe no incluyen una descripción formal del mecanismo de acción, pero la farmacología conocida del fármaco permite plantear la siguiente hipótesis: al reforzar la inhibición GABAérgica, podría reducir la hiperexcitabilidad cortical y trigeminovascular.

Existe además respaldo preclínico: el hemisuccinato de propofol suprime la depresión cortical propagada (PMID 22390898), considerada el correlato neural del aura migrañosa y un posible desencadenante del dolor. Esto ofrece una base plausible para un efecto abortivo en migraña refractaria.

La relación entre la indicación original (anestesia/sedación) y la nueva es de uso a dosis subanestésicas en entornos monitorizados (urgencias o sedación procedimental), no de extensión de la indicación original. Se trata de una dosis y un contexto de uso distintos.

**Nota sobre el nivel de evidencia:** el nivel L1 se asignó con base en el listado de un ensayo de Fase 2/3 y en la existencia de una comparación con placebo en adultos en urgencias (PMID 33070469). Los datos disponibles no incluyen resultados, por lo que L1 debe verificarse con los resultados publicados. Si el ensayo pivotal se considera solo de Fase 2 o con poder insuficiente, el nivel debería bajar a L2.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01604785](https://clinicaltrials.gov/study/NCT01604785) | Fase 2/3 | Completado | 74 | Propofol a dosis bajas como terapia abortiva de migraña pediátrica en urgencias; directamente relacionado con la indicación |
| [NCT02485418](https://clinicaltrials.gov/study/NCT02485418) | N/A | Completado | 40 | Infusión de propofol a dosis bajas como tratamiento abortivo de migraña en pediatría; evalúa eficacia, límites seguros de dosis y duración del efecto |
| [NCT02492295](https://clinicaltrials.gov/study/NCT02492295) | N/A | Terminado | 12 | Propofol a dosis bajas en migraña refractaria grave en urgencias; terminado anticipadamente, con conclusiones limitadas |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33070469](https://pubmed.ncbi.nlm.nih.gov/33070469/) | 2021 | ECA | Emerg Med Australas | Propofol vs. placebo en adultos con migraña aguda en urgencias; el desenlace primario fue la resolución de la cefalea a la hora |
| [29456086](https://pubmed.ncbi.nlm.nih.gov/29456086/) | 2018 | ECA | J Emerg Med | Propofol a dosis bajas en migraña pediátrica; dosis subanestésicas con perfil de efectos secundarios favorable y posible menor estancia |
| [32705801](https://pubmed.ncbi.nlm.nih.gov/32705801/) | 2020 | ECA piloto | Emerg Med Australas | Propofol a dosis de sedación procedimental vs. tratamiento estándar en el manejo inicial de la migraña en urgencias |
| [35402989](https://pubmed.ncbi.nlm.nih.gov/35402989/) | 2022 | ECA | Arch Acad Emerg Med | Propofol + granisetrón vs. propofol + metoclopramida en el manejo de síntomas de migraña aguda |
| [35573713](https://pubmed.ncbi.nlm.nih.gov/35573713/) | 2022 | ECA | Arch Acad Emerg Med | Sumatriptán/placebo vs. sumatriptán/propofol en migraña aguda |
| [31621134](https://pubmed.ncbi.nlm.nih.gov/31621134/) | 2020 | Revisión sistemática | Acad Emerg Med | Seguridad y eficacia de propofol en migraña aguda en urgencias; evidencia limitada |
| [39364614](https://pubmed.ncbi.nlm.nih.gov/39364614/) | 2024 | Revisión sistemática/metaanálisis | Headache | Comparación de agentes parenterales para reducir recaídas tras migraña aguda grave |
| [26790849](https://pubmed.ncbi.nlm.nih.gov/26790849/) | 2016 | Revisión sistemática | Headache | Tratamientos agudos de migraña pediátrica en urgencias |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guía | Headache | Actualización 2025 de la guía de la American Headache Society sobre tratamientos parenterales de la migraña aguda en urgencias |
| [27454834](https://pubmed.ncbi.nlm.nih.gov/27454834/) | 2016 | Revisión/serie de casos | Expert Rev Neurother | Perfil del propofol a dosis subanestésicas en migraña refractaria |

---

<!-- review:begin co-lt-20261225-propofol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Propofol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01746641](https://clinicaltrials.gov/study/NCT01746641) | Remifentanil Versus Propofol for TCI Sedation of Patients Undergoing Gastrointestinal Endoscopic Procedures | Phase 4 | Terminated | 69 | Fundación Universitaria de Ciencias de la Salud | 2010-01 – 2010-06 |
| [NCT02492282](https://clinicaltrials.gov/study/NCT02492282) | Evaluation of a Novel Closed-loop Propofol and Remifentanil System Guided by Bispectral Index Compared to a TCI Open-loop System | Phase 3 | Completed | 150 | Hospital Universitario San Vicente Fundación | 2015-06 – 2016-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-propofol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19917356 | PROPOFOL1% ( 10 MG / ML ). | EMULSION INYECTABLE | PROPOFOL | Vigente |
| 19937960 | PROFOL® 1%. | EMULSION INYECTABLE | PROPOFOL | Vigente |
| 20007502 | SPIVA® MCT - LCT | EMULSION INYECTABLE | PROPOFOL | Vigente |
| 20016507 | TROYPOFOL® EMULSION INYECTABLE | EMULSION INYECTABLE | PROPOFOL | Vigente |
| 20017881 | PROPOFOL 1% MCT | EMULSION INYECTABLE | PROPOFOL | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-propofol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Propofol los datos contienen 16 registro(s): 13 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | EMULSION INYECTABLE | 11 |
| Forma farmacéutica | INYECTABLES | 1 |
| Forma farmacéutica | EMULSIÓN | 1 |
| Titular del registro | FRESENIUS KABI AUSTRIA GMBH | 3 |
| Titular del registro | BAXTER PHARMACEUTICALS INDIA PRIVATE LIMITED | 2 |
| Titular del registro | SEVEN PHARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | B. BRAUN MELSULGEN AG | 1 |
| Titular del registro | TROIKAA PHARMACEUTICALS LIMITED | 1 |
| Titular del registro | SERANEST PHARMA LTDA. | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | PROPOFOL | 13 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 13 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-propofol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según la base de conocimiento (no según prospecto):** el grafo de conocimiento asocia propofol con epilepsia, trastornos hipotensivos, insuficiencia respiratoria, arteriosclerosis intracraneal, trastornos hereditarios del metabolismo lipídico e hiperlipidemia familiar.
- **Riesgos clínicos relevantes:** sedación, depresión respiratoria e hipotensión; el uso debe limitarse a entornos monitorizados (urgencias o procedimentales).
- **Señal cardiovascular:** reportes de caso describen espasmo coronario inducido por anestesia y angina vasoespástica revelada durante la anestesia con propofol.
- **Interacciones farmacológicas (100 registradas; se muestran las principales):**
  - Moderadas: morfina (incluida liposomal), opio, ondansetrón, granisetrón, dolasetrón, claritromicina, levofloxacino, cisaprida, famotidina, loperamida, bisacodilo, aceite de ricino, glicerina, lactitol, lactulosa, citrato de magnesio, hidróxido de magnesio y aceite mineral.
  - Leve: metronidazol.

<!-- review:begin co-lic-20261105-propofol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros están cancelados, por lo que actualmente no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-propofol-1 -->

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Hay un ensayo completado de Fase 2/3 y varios ECA publicados en migraña aguda (adultos y pediátrica) que respaldan la dirección, además de una base mecanística plausible. Sin embargo, no se dispone de resultados cuantitativos en los datos compilados y la evidencia es heterogénea.

<!-- review:begin co-lic-20261105-propofol-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Sin embargo, no se dispone de resultados cuantitativos en los datos compilados, la evidencia es heterogénea y los dos registros colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-propofol-2 -->

**Para avanzar se necesita:**
- Verificar el nivel L1 con los resultados publicados de los ensayos (NCT01604785 y PMID 33070469); si no se confirma, bajar a L2.
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones oficiales.
- Documentar el mecanismo de acción desde DrugBank.
- Definir un protocolo de uso limitado a entornos monitorizados, con vigilancia de sedación, función respiratoria y presión arterial.
- Evaluar la disponibilidad del producto en Colombia.

<!-- review:begin co-lic-20261125b-propofol-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Evaluar la disponibilidad de un producto con registro vigente en Colombia." Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-propofol-1 -->

---

### Otras indicaciones predichas (de menor prioridad)

| Indicación | Puntaje TxGNN | Nivel | Recomendación | Comentario |
|------|------|------|------|------|
| Migraña con aura del tronco encefálico | 0.9958 | L3 | Pregunta de investigación | Sin ensayos específicos; evidencia extrapolada de migraña general y respaldo preclínico sobre depresión cortical propagada |
| Angina de Prinzmetal | 0.9923 | L4 | Hold | Solo reportes de caso de espasmo coronario durante anestesia; señal de seguridad, no terapéutica |
| Síndrome nefrogénico de antidiuresis inapropiada | 0.9920 | L5 | Hold | Sin ensayos ni literatura; no se identifica vía mecanística plausible |
| Síndrome de Tourette | 0.9903 | L4 | Hold | Solo estudios de sedación durante cirugía de estimulación cerebral profunda; no evalúan eficacia terapéutica |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros están cancelados, por lo que actualmente no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Sin embargo, no se dispone de resultados cuantitativos en lo…» → «Sin embargo, no se dispone de resultados cuantitativos en lo…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «Evaluar la disponibilidad de un producto con registro vigente en…» → «Evaluar la disponibilidad del producto en Colombia.» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 13 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

