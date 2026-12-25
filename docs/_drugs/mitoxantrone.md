---
layout: default
title: Mitoxantrone
parent: Solo Predicción del Modelo (L5)
nav_order: 451
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "mitoxantrone"
predicted_indications: ["upper aerodigestive tract neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "head and neck cancer", "bladder exstrophy-epispadias-cloacal exstrophy complex"]
description: "Mitoxantrone: nueva indicación predicha, Upper aerodigestive tract neoplasm (nivel de evidencia L5). Indicación original: MITOXANTRONA"
---

# Mitoxantrone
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

## Mitoxantrone: Upper aerodigestive tract neoplasm
{: .text-alpha }

## Resumen en Una Frase

Mitoxantrona es un agente antineoplásico (antraquinona) con registro sanitario en Colombia en forma de solución inyectable, aunque el texto de indicación registrado no detalla la enfermedad original.
El modelo TxGNN predice que podría ser efectivo para **cáncer de cabeza y cuello** (la predicción con mayor respaldo clínico entre las candidatas), con **6 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MITOXANTRONA |
| Nueva Indicación Predicha | Upper aerodigestive tract neoplasm |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Proceed with Guardrails |

**Nota sobre la selección de la indicación:** el modelo generó 8 predicciones. Se eligió el cáncer de cabeza y cuello (posición 7 por puntaje) por ser la que cuenta con mayor evidencia clínica real. La predicción de mayor puntaje, neoplasia del tracto aerodigestivo superior (0.9978), solo alcanza nivel L3, sin ensayos registrados. Las demás predicciones son de evidencia limitada o nula: cáncer de pulmón de células pequeñas (L4), linfoma pulmonar primario (L3), leucemia mieloide crónica BCR-ABL1 positiva (L2, pero con evidencia indirecta y limitada a crisis blástica), y tres predicciones L5 sin respaldo (adenocarcinoma fetal de pulmón, blastoma pulmonar y complejo extrofia vesical-epispadias), esta última sin plausibilidad mecanística.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mitoxantrone (traducción no oficial): «La mitoxantrona, un agente reactivo con el ADN que se intercala en el ácido desoxirribonucleico (ADN) mediante puentes de hidrógeno, provoca entrecruzamientos y roturas de las cadenas. La mitoxantrona también interfiere con el ácido ribonucleico (ARN) y es un potente inhibidor de la topoisomerasa II, una enzima responsable de desenrollar y reparar el ADN dañado.» Texto original en inglés: "Mitoxantrone, a DNA-reactive agent that intercalates into deoxyribonucleic acid (DNA) through hydrogen bonding, causes crosslinks and strand breaks. Mitoxantrone also interferes with ribonucleic acid (RNA) and is a potent inhibitor of topoisomerase II, an enzyme responsible for uncoiling and repairing damaged DNA." ([DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae), versión del 2026-09-01; consultado el 2026-11-19). Según la información conocida, mitoxantrona es un inhibidor de la topoisomerasa II e intercalador del ADN con actividad citotóxica contra tumores sólidos y hematológicos, con un mecanismo similar al de las antraciclinas.

La indicación original no puede determinarse a partir del registro colombiano. Aun así, el uso de mitoxantrona como antineoplásico es bien conocido y, en la literatura, la actividad contra tumores de cabeza y cuello ya había sido explorada desde los años 80 en ensayos de fase II (por ejemplo, PMID 6511239 y 1650529) y en carcinoma adenoide quístico (EORTC, PMID 8922205). Los resultados históricos fueron modestos: algunos estudios reportaron respuestas parciales aisladas y otros no hallaron actividad antitumoral significativa.

Hoy el interés se concentra en la formulación liposomal, con un estudio de fase Ib completado y ensayos de fase II y III en carcinoma nasofaríngeo. Esto hace razonable la predicción del modelo, aunque la eficacia aún debe confirmarse en ensayos controlados.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04902027](https://clinicaltrials.gov/study/NCT04902027) | Fase 1b | Completado | 45 | Mitoxantrona liposomal en cáncer de cabeza y cuello recurrente/metastásico; estudio multicéntrico de brazo único sobre seguridad y eficacia |
| [NCT05717764](https://clinicaltrials.gov/study/NCT05717764) | Fase 3 | Aún no recluta | 500 | Mitoxantrona liposomal + capecitabina vs. capecitabina sola en carcinoma nasofaríngeo recurrente/metastásico tras fracaso de platino |
| [NCT06472713](https://clinicaltrials.gov/study/NCT06472713) | Fase 2 | Reclutando | 32 | Mitoxantrona liposomal + bloqueo de PD-1 en carcinoma nasofaríngeo previamente tratado |
| [NCT06892431](https://clinicaltrials.gov/study/NCT06892431) | Fase 2 | Aún no recluta | 150 | JMT101 + mitoxantrona liposomal en carcinoma nasofaríngeo tras al menos dos líneas previas |
| [NCT07070479](https://clinicaltrials.gov/study/NCT07070479) | Fase 2 | Reclutando | 208 | Estudio adaptativo bayesiano con cuatro brazos en carcinoma nasofaríngeo resistente a PD-1; la mitoxantrona liposomal + anti-PD-1 es uno de ellos |
| [NCT07354698](https://clinicaltrials.gov/study/NCT07354698) | Fase 4 | Aún no recluta | 114 | Uso como trazador linfático en cirugía robótica transoral de cáncer de tiroides (uso de imagen, no antitumoral) |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39952083](https://pubmed.ncbi.nlm.nih.gov/39952083/) | 2025 | Estudio clínico fase 1b | Oral Oncology | Evalúa seguridad y eficacia de mitoxantrona liposomal (PLM60) en carcinoma escamoso de cabeza y cuello recurrente/metastásico |
| [8922205](https://pubmed.ncbi.nlm.nih.gov/8922205/) | 1996 | Ensayo fase II | Annals of Oncology | Estudio EORTC de mitoxantrona en carcinoma adenoide quístico de cabeza y cuello |
| [1650529](https://pubmed.ncbi.nlm.nih.gov/1650529/) | 1991 | Ensayo fase II | Am J Clin Oncol | 19 pacientes con carcinoma de cabeza y cuello; dosis ajustadas según nadir leucocitario |
| [11290867](https://pubmed.ncbi.nlm.nih.gov/11290867/) | 2001 | Ensayo fase II | Anti-Cancer Drugs | Ifosfamida + mitoxantrona en carcinoma escamoso recurrente/metastásico de cabeza y cuello |
| [12045460](https://pubmed.ncbi.nlm.nih.gov/12045460/) | 2002 | Ensayo fase II | Anti-Cancer Drugs | Mitoxantrona + cisplatino en tumores de glándulas salivales recurrentes/metastásicos (14 pacientes) |
| [6511243](https://pubmed.ncbi.nlm.nih.gov/6511243/) | 1984 | Ensayo fase II | Invest New Drugs | Southwest Oncology Group: sin actividad antitumoral significativa en carcinoma escamoso avanzado (1 respuesta parcial en 22 pacientes) |
| [4066226](https://pubmed.ncbi.nlm.nih.gov/4066226/) | 1985 | Ensayo fase II | Invest New Drugs | Southeastern Cancer Study Group: 53 pacientes evaluables con carcinoma escamoso avanzado |
| [34659878](https://pubmed.ncbi.nlm.nih.gov/34659878/) | 2021 | Revisión | Am J Cancer Res | Terapias sistémicas para el carcinoma adenoide quístico de glándulas salivales |
| [31324333](https://pubmed.ncbi.nlm.nih.gov/31324333/) | 2019 | Revisión sistemática | Bulletin du Cancer | Tratamientos sistémicos del carcinoma adenoide quístico de cabeza y cuello metastásico o recurrente |
| [1735075](https://pubmed.ncbi.nlm.nih.gov/1735075/) | 1992 | Estudio farmacocinético | Cancer | Farmacocinética y farmacodinamia en 15 pacientes con carcinoma nasofaríngeo avanzado |

---

<!-- review:begin co-lt-20261225-mitoxantrone-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Mitoxantrone como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Sociedad de Oncologia y Hematologia del Cesar · Clinica Imbanaco S.A.S | 2015-02-16 – 2024-06-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-mitoxantrone-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20063702 | MITOXANTRONA 20 MG / 10 ML | SOLUCION INYECTABLE | MITOXANTRONA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (inhibidor de topoisomerasa II / intercalador del ADN, antraquinona similar a las antraciclinas) |
| Riesgo de Mielosupresión | Alto: la leucopenia y la trombocitopenia son toxicidades principales descritas en los estudios de fase II |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Ítems de Monitoreo | Hemograma con diferencial, función hepática y renal, y fracción de eyección del ventrículo izquierdo (LVEF) por cardiotoxicidad acumulativa |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-mitoxantrone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mitoxantrone los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | BLAU FARMACÉUTICA COLOMBIA S.A.S. | 1 |
| Descripción ATC | MITOXANTRONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mitoxantrone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, insuficiencia cardíaca, trombocitopenia, neutropenia, agranulocitosis, leucopenia, anemia (incluida la macrocítica), epilepsia, enfermedades infecciosas (incluidas las fúngicas y la dermatofitosis).
- **Interacciones farmacológicas:** se identificaron 355 interacciones. Entre las principales:
  - Mayor: dolasetrón.
  - Moderada: claritromicina, eliglustat, rolapitant.
  - Menor: levofloxacino.
  - Otras con nivel no clasificado: metformina, lansoprazol, anfotericina B, hidrocortisona, omeprazol, pantoprazol, morfina y otras.
- **Riesgos señalados en el análisis de la predicción:** cardiotoxicidad acumulativa, mielosupresión y riesgo de leucemia secundaria.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen estudios históricos de fase II con resultados mixtos y, sobre todo, ensayos modernos con formulación liposomal (fase Ib completada, fase II en curso y fase III planificada) en cáncer de cabeza y cuello, en especial carcinoma nasofaríngeo. La evidencia es suficiente para continuar la evaluación, pero la eficacia aún no está confirmada en ensayos controlados.

<!-- review:begin co-lic-20261105-mitoxantrone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La evidencia es suficiente para continuar la evaluación, pero la eficacia aún no está confirmada en ensayos controlados, y el único registro local está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mitoxantrone-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), una brecha bloqueante para el tamizaje de seguridad.
- Complementar los datos del mecanismo de acción desde DrugBank.
- Esperar los resultados de los ensayos de fase II y III con mitoxantrona liposomal; la formulación liposomal no está registrada en Colombia, por lo que habría que evaluar su disponibilidad.
- Definir un plan de monitoreo cardíaco (LVEF), hematológico y de interacciones farmacológicas.
- Evaluar la vía regulatoria.

<!-- review:begin co-lic-20261105-mitoxantrone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la vía regulatoria dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mitoxantrone-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el único registro local está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

