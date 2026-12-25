---
layout: default
title: Nifurtimox
parent: Solo Predicción del Modelo (L5)
nav_order: 467
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Nifurtimox: nueva indicación predicha, Analbuminemia congénita (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo indica \"NIFURT…"
monitor_inn: "NIFURTIMOX"
predicted_indications: ["congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "blood group incompatibility", "monoclonal gammopathy", "premalignant hematological system disease", "hematological disease associated with an acquired peripheral neuropathy"]
---

# Nifurtimox
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Nifurtimox: De Indicación Original (no especificada en el registro) a Analbuminemia Congénita
{: .text-alpha }

## Resumen en Una Frase

Nifurtimox es un antiprotozoario del grupo de los nitrofuranos, registrado en Colombia bajo la marca Lampit®, cuyo texto de indicación en el registro sanitario solo indica el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **analbuminemia congénita**, con una puntuación muy alta (0.9958), pero con **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "NIFURTIMOX") |
| Nueva Indicación Predicha | Analbuminemia congénita |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Nifurtimox (traducción no oficial): «El nifurtimox es un fármaco antiprotozoario. […] El mecanismo de acción del nifurtimox no se comprende por completo. Los estudios sugieren que el nifurtimox es metabolizado/activado por nitrorreductasas (NTR) de tipo I (insensibles al oxígeno) y de tipo II (sensibles al oxígeno), lo que da lugar a la producción de metabolitos intermedios tóxicos y/o especies reactivas de oxígeno que inducen daño en el ADN y muerte celular tanto de las formas intracelulares como de las extracelulares de T. cruzi.» Texto original en inglés: "Nifurtimox is an antiprotozoal drug. […] The mechanism of action of nifurtimox is not fully understood. Studies suggest that nifurtimox is metabolized/activated, by Type I (oxygen insensitive) and Type II (oxygen sensitive) nitoreductases (NTR) leading to production of toxic intermediate metabolites and/or reactive oxygen species that induce DNA damage and cell death of both intracellular and extracellular forms of T. cruzi." ([DailyMed: Lampit (nifurtimox) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90d09714-a8b1-4696-8ada-f99dc54d0721), versión del 2026-03-03; consultado el 2026-11-19). Según la información conocida, nifurtimox es un antiprotozoario nitrofurano cuya actividad depende de la nitrorreducción y la generación de especies reactivas de oxígeno y nitrógeno en los tripanosomas.

La analbuminemia congénita es un trastorno genético raro de la síntesis de albúmina, causado por variantes del gen ALB. **No se identifica ninguna vía plausible** que conecte el mecanismo del fármaco con la corrección de la deficiencia de albúmina. La puntuación alta de TxGNN (0.9958) es solo una predicción del modelo TxGNN (aprendizaje profundo) y no está respaldada por datos clínicos ni de literatura.

En conclusión, esta predicción debe considerarse una señal computacional sin sustento biológico demostrado.

### Otras indicaciones predichas (todas con evidencia L5 y recomendación Hold)

| Rango | Enfermedad | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Hiperamilasemia | 0.9947 | Es un hallazgo de laboratorio, no una enfermedad diana; nifurtimox no modula la amilasa |
| 3 | Síndrome de hiperviscosidad policlonal | 0.9947 | Sin efecto conocido sobre inmunoglobulinas ni viscosidad plasmática |
| 4 | Incompatibilidad de grupo sanguíneo | 0.9924 | El mecanismo oxidativo podría ser riesgoso en contextos hemolíticos (p. ej., deficiencia de G6PD) |
| 5 | Gammapatía monoclonal | 0.9916 | Sin evidencia en trastornos de células plasmáticas |
| 6 | Enfermedad hematológica premaligna | 0.9911 | Relación riesgo-beneficio desfavorable en población asintomática |
| 7 | Enfermedad hematológica asociada a neuropatía periférica adquirida | 0.9906 | Preocupación de seguridad: nifurtimox se asocia con neuropatía periférica |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-nifurtimox-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a BAYER AG y están cancelados; actualmente no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nifurtimox-2 -->

---

<!-- review:begin co-lt-20261225-nifurtimox-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Nifurtimox como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02369978](https://clinicaltrials.gov/study/NCT02369978) | CHICAMOCHA 3 - Equivalence of Usual Interventions for Trypanosomiasis (EQUITY) | Phase 2/3 | Unknown | 500 | Fundación Oftalmológica de Santander - Clínica Ardila Lulle (FOSCAL) | 2015-08 – 2019-02 |
| [NCT02625974](https://clinicaltrials.gov/study/NCT02625974) | A Study to Learn How Well Nifurtimox Works and How Safe it is in Children Aged 0 to 17 Years With Chagas' Disease, an Inflammatory, Infectious Disease… | Phase 3 | Completed | 330 | Soledad · Yopal · Santa Marta y 1 centro(s) más | 2016-01-27 – 2021-08-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-nifurtimox-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20215184 | LAMPIT® 30MG COMPRIMIDOS | TABLETA | NIFURTIMOX | Vigente |
| 20215915 | LAMPIT® 120MG | TABLETA | NIFURTIMOX | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-nifurtimox-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Nifurtimox los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 2 |
| Titular del registro | BAYER AG | 2 |
| Descripción ATC | NIFURTIMOX | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-nifurtimox-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (5 registradas):
  - **Etanol**: gravedad **mayor**.
  - **Ritonavir**: gravedad moderada.
  - **Tipranavir**: gravedad moderada.
  - ***Bifidobacterium longum infantis***: gravedad moderada.
  - ***Lactobacillus acidophilus***: gravedad moderada.
- **Alertas derivadas del análisis de las predicciones**: nifurtimox se asocia con neuropatía periférica y otros efectos neurológicos adversos, por lo que su uso en afecciones que ya involucran neuropatía requeriría una justificación sólida. Además, su mecanismo de estrés oxidativo podría ser peligroso en contextos hemolíticos (p. ej., deficiencia de G6PD).

Para advertencias y contraindicaciones formales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre nifurtimox y la analbuminemia congénita. Además, hay señales de seguridad relevantes.

<!-- review:begin co-lic-20261105-nifurtimox-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el fármaco no tiene registros vigentes en Colombia y hay señales de seguridad relevantes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nifurtimox-3 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA para advertencias y contraindicaciones (brecha de seguridad bloqueante).
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar la indicación original aprobada, ya que el registro solo contiene el nombre del principio activo.
- Realizar estudios preclínicos o de mecanismo que justifiquen un vínculo biológico con la nueva indicación.
- Considerar priorizar otras predicciones solo si aparece evidencia independiente; hasta ahora ninguna tiene respaldo.

<!-- review:begin co-lic-20261031-nifurtimox-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Evaluar la situación regulatoria (registros cancelados) y la compatibilidad de vías de administración. / Considerar priorizar otras predicciones solo si aparece evidencia independiente; hasta ahora ninguna tiene respaldo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-nifurtimox-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Evaluar la situación regulatoria (registros cancelados) y la compatibilidad de vías de administración" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a BAYER AG y están cancelados; actualmente no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el fármaco no tiene registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lampit (nifurtimox) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90d09714-a8b1-4696-8ada-f99dc54d0721) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

