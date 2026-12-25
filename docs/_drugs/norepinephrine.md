---
layout: default
title: Norepinephrine
parent: Evidencia Moderada (L3-L4)
nav_order: 471
evidence_level: L4
indication_count: 3
last_modified_at: 2026-11-24
description: "Norepinephrine: nueva indicación predicha, Enfermedad pulmonar obstructiva (nivel de evidencia L4). Indicación original: Norepinefrina"
monitor_inn: "norepinephrine"
predicted_indications: ["obstructive lung disease", "respiratory malformation", "Rienhoff syndrome"]
---

# Norepinephrine
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Norepinefrina: De Indicación Original (Norepinefrina inyectable) a Enfermedad Pulmonar Obstructiva
{: .text-alpha }

## Resumen en Una Frase

La norepinefrina es un vasopresor inyectable que actúa sobre los receptores adrenérgicos; en los registros sanitarios de Colombia figura simplemente como "norepinefrina" en solución inyectable, sin un texto de indicación detallado.
El modelo TxGNN predice que podría ser efectivo para **enfermedad pulmonar obstructiva**, pero solo hay **1 ensayo clínico** de relevancia baja (no evalúa norepinefrina para esta enfermedad) y **20 publicaciones** de carácter descriptivo.
La predicción es, por ahora, una hipótesis computacional sin respaldo clínico directo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Norepinefrina (el registro no detalla la indicación; uso como vasopresor inyectable) |
| Nueva Indicación Predicha | Enfermedad pulmonar obstructiva |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Norepinephrine (traducción no oficial): «La norepinefrina es un vasoconstrictor periférico (acción alfaadrenérgica) y un estimulante inotrópico del corazón y dilatador de las arterias coronarias (acción betaadrenérgica).» Texto original en inglés: "Norepinephrine is a peripheral vasoconstrictor (alpha-adrenergic action) and an inotropic stimulator of the heart and dilator of coronary arteries (beta-adrenergic action)." ([DailyMed: Norepinephrine Bitartrate In Dextrose (norepinephrine bitartrate) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be3c6f4f-54fc-4cb3-a299-8a022515d396), versión del 2026-10-27; consultado el 2026-11-19). Según la información conocida, la norepinefrina es una catecolamina que activa los receptores adrenérgicos alfa y beta-1, con efecto vasopresor sistémico.

La literatura recuperada indica que la señalización adrenérgica y neuroinmune participa en el tono de la vía aérea, la inflamación y la fisiopatología del asma y la EPOC (por ejemplo, PMID 29696025, 41601146 y 21271508). Esto aporta un vínculo biológico plausible con la enfermedad pulmonar obstructiva.

Sin embargo, el vínculo es indirecto y descriptivo. La norepinefrina sistémica no tiene un papel establecido como broncodilatador, y sus efectos alfa y beta-1 podrían aumentar el riesgo cardíaco y hemodinámico en pacientes con EPOC e hipoxemia. El puntaje alto de TxGNN (0.9984) es solo una predicción computacional y no constituye evidencia clínica.

Otras dos indicaciones predichas tienen aún menos sustento: "malformación respiratoria" (nivel L5; la literatura se refiere a neurofisiología básica y a exposición prenatal a psicofármacos, sin beneficio terapéutico plausible) y "síndrome de Rienhoff" (nivel L5; sin ensayos ni literatura).

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02966665](https://clinicaltrials.gov/study/NCT02966665) | Fase 1 | Reclutando | 420 | Función vascular, rehabilitación en hipertensión y retroalimentación aferente del músculo esquelético con ejercicio. No evalúa norepinefrina para enfermedad pulmonar obstructiva; relevancia baja (grado C). |

---

## Evidencia de Literatura

Se presentan las publicaciones más relevantes; no se identificaron ensayos clínicos aleatorizados.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [29696025](https://pubmed.ncbi.nlm.nih.gov/29696025/) | 2018 | Revisión | Front Immunol | Señalización adrenérgica en la interfaz entre asma alérgica e infecciones virales |
| [41601146](https://pubmed.ncbi.nlm.nih.gov/41601146/) | 2026 | Revisión | Ann Med | Circuitos neuroinmunes en la fisiopatología respiratoria |
| [21271508](https://pubmed.ncbi.nlm.nih.gov/21271508/) | 2011 | Revisión | Pneumologie | Inervación de las vías aéreas en asma y EPOC; papel de la norepinefrina en fibras simpáticas |
| [3332227](https://pubmed.ncbi.nlm.nih.gov/3332227/) | 1987 | Revisión | Crit Care Clin | Catecolaminas (norepinefrina, epinefrina, dopamina) en cuidados críticos |
| [24486056](https://pubmed.ncbi.nlm.nih.gov/24486056/) | 2014 | Revisión | Semin Immunol | Regulación neuroendocrina de la inflamación |
| [40870471](https://pubmed.ncbi.nlm.nih.gov/40870471/) | 2025 | Revisión | Medicina (Kaunas) | Ansiedad y depresión como comorbilidades de la EPOC |
| [3966494](https://pubmed.ncbi.nlm.nih.gov/3966494/) | 1985 | Cohorte | Am J Med | Efecto de la hipoxemia sobre la excreción de sodio y agua en enfermedad pulmonar obstructiva crónica |
| [22005192](https://pubmed.ncbi.nlm.nih.gov/22005192/) | 2011 | Cohorte | Adv Cardiol | Cambios hemodinámicos y autonómicos en adultos con apnea obstructiva del sueño |
| [27219496](https://pubmed.ncbi.nlm.nih.gov/27219496/) | 2016 | Guía | Endocr Pract | Guías de práctica clínica para el manejo de la obesidad (relación indirecta con la indicación) |

---

<!-- review:begin co-lt-20261225-norepinephrine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Norepinephrine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06559306](https://clinicaltrials.gov/study/NCT06559306) | Phase 3 Study of Adjunctive Treatment With Seltorexant in Adult and Elderly Participants With Major Depressive Disorder and Insomnia Symptoms | Phase 3 | Active Not Recruiting | 788 | Centro de Investigaciones y Proyectos en Neurociencias CIPNA · HOMO - ESE Hospital Mental de Antioquia · Centro de Investigaciones del Sistema Nervioso Grupo Cisne Ltda. y 1 centro(s) más | 2024-07-25 – 2029-05-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-norepinephrine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19940783 | ADS-NOLTRON® SOLUCION INYECTABLE 4 MG/4 ML | SOLUCION INYECTABLE | NOREPINEFRINA | Vigente |
| 20056358 | NOREPINEFRINA 4 MG/4ML | SOLUCION INYECTABLE | NOREPINEFRINA | Vigente |
| 20273430 | PRIDAM® 4MG / 4ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | NOREPINEFRINA | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-norepinephrine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Norepinephrine los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Titular del registro | ADS PHARMA S.A.S. | 1 |
| Titular del registro | LABORATORIOS RYAN DE COLOMBIA S.A.S | 1 |
| Titular del registro | PISA FARMACÉUTICA DE COLOMBIA S.A. | 1 |
| Descripción ATC | NOREPINEFRINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-norepinephrine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto)**: el grafo de conocimiento de TxGNN asocia la norepinefrina con contraindicación en trastorno hipertensivo, hipertensión y enfermedad trombótica.
- **Interacciones farmacológicas**: se identificaron 70 interacciones; las principales mostradas, todas de nivel moderado, incluyen antidiabéticos (acarbosa, metformina, pioglitazona, repaglinida, insulinas aspart, degludec y detemir), agonistas GLP-1 (albiglutida, dulaglutida, semaglutida), inhibidores de DPP-4 (alogliptina, linagliptina, saxagliptina, sitagliptina), inhibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina), clorpropamida, y los anorexígenos dietilpropión y fentermina.
- **Consideración adicional**: en pacientes con EPOC e hipoxemia, la acción vasopresora y cardioestimulante podría elevar el riesgo hemodinámico y cardíaco.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo y en literatura mecanística indirecta (nivel L4). No hay ensayos que evalúen norepinefrina en enfermedad pulmonar obstructiva, no existe papel terapéutico establecido como broncodilatador, y el medicamento figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).

<!-- review:begin co-lic-20261201s-norepinephrine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "No hay ensayos que evalúen norepinefrina en enfermedad pulmonar obstructiva, no existe papel terapéutico establecido como broncodilatador, y los 3 registros sanitarios en Colombia (3 de 3) están vigentes." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-norepinephrine-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), ya que actualmente impide el tamizaje de seguridad.
- Completar los datos del mecanismo de acción (consulta a DrugBank).
- Estudios preclínicos o de mecanismo que justifiquen un efecto beneficioso en vía aérea sin riesgo cardiovascular inaceptable.
- Evaluar la viabilidad regulatoria y comercial.
- Definir vía de administración y formulación adecuadas para el uso pulmonar, si se justificara continuar.

<!-- review:begin co-lic-20261105-norepinephrine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la viabilidad regulatoria y comercial, dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-norepinephrine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Norepinephrine Bitartrate In Dextrose (norepinephrine bitartrate) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be3c6f4f-54fc-4cb3-a299-8a022515d396) |
| 2026-12-01 | „3 registros (3 de 3) vigentes“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

