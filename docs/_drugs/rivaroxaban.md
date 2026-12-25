---
layout: default
title: Rivaroxaban
parent: Solo Predicción del Modelo (L5)
nav_order: 568
evidence_level: L5
indication_count: 4
drugbank_id: DB06228
last_modified_at: 2026-11-24
description: "Rivaroxaban: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L5). Indicación original: Rivaroxabán"
monitor_inn: "RIVAROXABAN"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Rivaroxabán: De Indicación Original (Anticoagulación) a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Rivaroxabán es un anticoagulante oral que inhibe el factor Xa y se usa para prevenir y tratar eventos tromboembólicos. El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, pero **no hay ensayos clínicos** y la literatura recuperada **no evalúa** rivaroxabán como tratamiento de esta enfermedad. La predicción se apoya únicamente en el modelo computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Rivaroxabán (el registro sanitario no detalla el texto de la indicación; el uso conocido es anticoagulación) |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rivaroxaban (traducción no oficial): «XARELTO es un inhibidor selectivo del FXa. No requiere un cofactor (como la antitrombina III) para su actividad. El rivaroxabán inhibe el FXa libre y la actividad de la protrombinasa. El rivaroxabán no tiene un efecto directo sobre la agregación plaquetaria, pero inhibe indirectamente la agregación plaquetaria inducida por la trombina.» Texto original en inglés: "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610), versión del 2026-09-10; consultado el 2026-11-19). Según la información conocida, rivaroxabán es un inhibidor directo del factor Xa, y su eficacia en la prevención y el tratamiento del tromboembolismo venoso y de eventos embólicos asociados a fibrilación auricular está bien establecida.

La conexión con la artritis reumatoide es solo una hipótesis indirecta: la **trombo-inflamación**. Las enfermedades autoinmunes se asocian con un estado de hipercoagulabilidad (la generación de trombina está alterada), y la señalización del factor Xa y la trombina puede favorecer la inflamación.

Esta relación es de nivel hipotético. La anticoagulación podría, como máximo, reducir el riesgo trombótico, pero no hay evidencia de que modifique la actividad de la enfermedad articular. El puntaje alto del modelo no equivale a respaldo clínico.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para artritis reumatoide.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Revisión | JAMA | Diagnóstico y tratamiento del tromboembolismo venoso de miembros inferiores; incidencia de TVP de 88 a 112 por 100 000 personas-año. No trata artritis reumatoide. |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Revisión | La Revue de médecine interne | El ensayo de generación de trombina es útil para evaluar hipercoagulabilidad en enfermedades autoinmunes. Respalda indirectamente el vínculo trombo-inflamatorio. |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohorte | PLoS One | Adherencia a rivaroxabán frente a apixabán en fibrilación auricular no valvular. No trata artritis reumatoide. |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Reporte de caso | Cureus | Paciente de 88 años con enfermedad renal crónica y artritis reumatoide tratada con esteroides orales que sufrió eventos embólicos pese a anticoagulación. Es un contexto de comorbilidad, no de eficacia. |

---

<!-- review:begin co-lt-20261225-rivaroxaban-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Rivaroxaban como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01776424](https://clinicaltrials.gov/study/NCT01776424) | Rivaroxaban for the Prevention of Major Cardiovascular Events in Coronary or Peripheral Artery Disease | Phase 3 | Completed | 27395 | Barranquilla · Manizales · Cartagena y 9 centro(s) más | 2013-02-28 – 2021-06-15 |
| [NCT00809965](https://clinicaltrials.gov/study/NCT00809965) | An Efficacy and Safety Study for Rivaroxaban in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 15526 | Armenia · Barranquilla · Bogotá Dc y 5 centro(s) más | 2008-11 – 2011-09 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Barranquilla · Barranquilla Atlántico Atlanti · Bogota D C y 8 centro(s) más | 2006-12 – 2010-09 |
| [NCT02111564](https://clinicaltrials.gov/study/NCT02111564) | A Study of Rivaroxaban (JNJ-39039039) on the Venous Thromboembolic Risk in Post-Hospital Discharge Patients | Phase 3 | Completed | 12024 | Armenia · Barranquilla · Bogotá y 5 centro(s) más | 2014-01-07 – 2018-05-03 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Medellín · Bogotá · Cali | 2007-12 – 2010-11 |
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | Biomelab SAS · Clinica de la Costa LTDA · Instituto de Neumologico del Oriente | 2020-04-21 – 2022-12-30 |
| [NCT00329628](https://clinicaltrials.gov/study/NCT00329628) | Rivaroxaban (10mg) Given Once Daily in Patients Undergoing Total Hip Replacement Compared to Enoxaparin | Phase 3 | Completed | 4541 | Bogotá | 2006-02 – 2007-03 |
| [NCT00361894](https://clinicaltrials.gov/study/NCT00361894) | Regulation of Coagulation in Orthopedic Surgery to Prevent Deep Vein Thrombosis (DVT) and Pulmonary Embolism (PE). A Study of BAY 59-7939 in the Preve… | Phase 3 | Completed | 2531 | Bogotá · Cali · Medellín | 2006-02 – 2007-01 |
| [NCT00332020](https://clinicaltrials.gov/study/NCT00332020) | Regulation of Coagulation in Orthopedic Surgery to Prevent DVT and PE, a Controlled, Double-blind, Randomized Study of BAY 59-7939 in the Extended Pre… | Phase 3 | Completed | 2457 | Barranquilla · Bogotá · Cali y 1 centro(s) más | 2006-02 – 2007-06 |
| [NCT00839163](https://clinicaltrials.gov/study/NCT00839163) | Oral Direct Factor Xa Inhibitor BAY59-7939 in Patients With Acute Symptomatic Proximal Deep Vein Thrombosis(ODIXa-DVT) | Phase 2 | Completed | 613 | Barranquilla · Bogotá · Medellín | 2004-03 – 2005-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 10 registros; la tabla muestra 10, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-rivaroxaban-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19998726 | XARELTO® COMPRIMIDOS RECUBIERTOS 10 MG | TABLETA CUBIERTA CON PELICULA | RIVAROXABAN | Vigente |
| 20029235 | XARELTO® 20 MG COMPRIMIDOS RECUBIERTOS | TABLETA CUBIERTA CON PELICULA | RIVAROXABAN | Vigente |
| 20029236 | XARELTO® 15 MG COMPRIMIDOSRECUBIERTOS | TABLETA CUBIERTA CON PELICULA | RIVAROXABAN | Vigente |
| 20067147 | XARELTO® 2.5 MG COMPRIMIDOS RECUBIERTOS | TABLETA RECUBIERTA | RIVAROXABAN | Vigente |
| 20121065 | VAROXRED TABLETAS 10 MG | TABLETA RECUBIERTA | RIVAROXABAN | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-rivaroxaban-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rivaroxaban los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 14 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 3 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | BAYER A.G. | 4 |
| Titular del registro | DR. REDDYS LABORATORIES LIMITED | 2 |
| Titular del registro | GENFAR S.A | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A. | 2 |
| Titular del registro | DR. REDDY´SLABORATORIES LIMITED | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | RIVAROXABAN | 18 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rivaroxaban-1 -->

## Consideraciones de Seguridad

- **Enfermedades con riesgo de contraindicación según el grafo de conocimiento** (no provienen del prospecto): insuficiencia hepática, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar y trastornos de la coagulación sanguínea.
- **Interacciones farmacológicas** (100 interacciones identificadas; se destacan las de nivel mayor):
  - Ácido acetilsalicílico (mayor)
  - Cobicistat (mayor)
  - Deferasirox (mayor)
  - Ibritumomab tiuxetán (mayor)
  - Tositumomab (I-131) (mayor)
  - Entre las de nivel moderado figuran aprepitant, dexametasona, cimetidina, claritromicina, miconazol y clotrimazol.
- **Contexto de VIH:** los antirretrovirales potenciados con ritonavir o cobicistat inhiben CYP3A4 y la glicoproteína P, lo que aumenta la exposición a rivaroxabán y el riesgo de sangrado.

<!-- review:begin co-lic-20261105-rivaroxaban-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cinco registros sanitarios están **cancelados**; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rivaroxaban-1 -->

No se dispone de las advertencias y contraindicaciones del prospecto; consultar el prospecto para completar la información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Pese al puntaje alto de TxGNN, no existen ensayos clínicos ni estudios que evalúen rivaroxabán en artritis reumatoide, y no hay un mecanismo creíble de modificación de la enfermedad. Además, falta la información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-rivaroxaban-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros sanitarios vigentes en Colombia y falta la información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rivaroxaban-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Estudios preclínicos que respalden el vínculo trombo-inflamatorio en artritis reumatoide.
- Evaluar la relevancia clínica de los otros candidatos predichos, aunque ninguno cuenta con respaldo: gota (L5, sin mecanismo creíble), infección por VIH (L4, la literatura se refiere a interacciones de seguridad, no a eficacia) y síndrome de braquidactilia-sindactilia (L5, sin datos).
- Confirmar el estatus regulatorio local, dado que el medicamento está comercializado y cuenta con licencias vigentes.

<!-- review:begin co-lic-20261112-rivaroxaban-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "5 licencias vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-rivaroxaban-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cinco registros sanitarios están **cancelados**; no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros sanitarios vigentes en Colombia y" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 10 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

