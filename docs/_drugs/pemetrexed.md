---
layout: default
title: Pemetrexed
parent: Solo Predicción del Modelo (L5)
nav_order: 506
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: nueva indicación predicha, Pleural adenomatoid tumor (nivel de evidencia L5). Indicación original: PEMETREXED"
---

# Pemetrexed
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Resumen en Una Frase

Pemetrexed es un antifolato multidiana. En los registros sanitarios de INVIMA su indicación aparece solo con el nombre del principio activo, sin un texto de indicación detallado. El modelo TxGNN predice que podría ser efectivo para **mesotelioma peritoneal maligno**, con **7 ensayos clínicos** y **20 publicaciones** que respaldan esta dirección. La evidencia es de Fase 2 o extrapolada desde el mesotelioma pleural.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PEMETREXED |
| Nueva Indicación Predicha | Pleural adenomatoid tumor |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información conocida, pemetrexed es un antifolato multidiana que inhibe la timidilato sintasa (TS), la dihidrofolato reductasa (DHFR) y la GARFT. Así bloquea la síntesis de purinas y pirimidinas en células de rápida división.

El mesotelioma peritoneal y el pleural comparten histología y biología. La combinación pemetrexed + platino es el tratamiento de referencia en el mesotelioma pleural, por lo que su eficacia es plausible en el peritoneo. Los estudios de mesotelioma peritoneal son escasos por la baja incidencia, y las recomendaciones de tratamiento sistémico se extrapolan en gran parte de los ensayos en mesotelioma pleural.

Una limitación importante: no existe un ensayo de Fase 3 específico para mesotelioma peritoneal. El ensayo NCT00061477 incluyó pacientes pleurales y peritoneales de forma conjunta, por lo que no se puede aislar el efecto en el peritoneo.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Fase 2 | Completado | 48 | Pemetrexed + gemcitabina como primera línea en mesotelioma pleural o peritoneal; subgrupos mezclados |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Fase 2 | Reclutando | 66 | Quimioterapia (carboplatino, pemetrexed, bevacizumab) con o sin atezolizumab en mesotelioma peritoneal; sin resultados aún |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Fase 2 | Reclutando | 28 | Sintilimab + bevacizumab con pemetrexed y cisplatino en mesotelioma peritoneal irresecable; brazo único |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Fase 1 | Completado | 19 | Dosis máxima tolerada de cisplatino, pemetrexed e imatinib en mesotelioma metastásico o irresecable |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Fase 1/2 | Activo, sin reclutar | 30 | TRC102 con cisplatino y pemetrexed en tumores sólidos avanzados; el mesotelioma es un subgrupo |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Fase 2 | Suspendido | 66 | PIPAC más quimioterapia sistémica (cisplatino + pemetrexed) frente a quimioterapia sola |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Fase 2 | Reclutando | 64 | Quimioterapia intraperitoneal frente a intravenosa tras cirugía citorreductora y HIPEC; el papel de pemetrexed no es claro |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Estudio de eficacia y seguridad | Jpn J Clin Oncol | Pemetrexed + cisplatino en primera línea en mesotelioma peritoneal avanzado |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Comparativo retrospectivo | Clin Med Insights Oncol | Compara regímenes de pemetrexed-platino y gemcitabina-platino en primera línea |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospectivo | Expert Rev Anticancer Ther | Eficacia de pemetrexed + cisplatino en primera línea |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Serie de una institución | Tumori | Eficacia y seguridad de pemetrexed-cisplatino en pacientes sin quimioterapia previa |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Revisión | J Natl Compr Canc Netw | Opciones sistémicas: inmunoterapia (nivolumab + ipilimumab) o quimioterapia con pemetrexed, extrapoladas del mesotelioma pleural |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Estudio multicéntrico | Ann Surg Oncol | Estrategias de tratamiento y resultados en mesotelioma peritoneal |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Revisión | Cancers | Ruta diagnóstica y terapéutica; supervivencia mediana de 34 a 92 meses con cirugía citorreductora + HIPEC en pacientes seleccionados |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Revisión | Transl Lung Cancer Res | Revisión del mesotelioma peritoneal maligno |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | Revisión | J Gastrointest Oncol | Diagnóstico y manejo del mesotelioma peritoneal maligno |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Revisión | J Clin Med | Cirugía citorreductora e HIPEC como tratamiento inicial preferido en pacientes seleccionados |

---

<!-- review:begin co-lt-20261225-pemetrexed-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Pemetrexed como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0273 · Local Institution - 0237 · Local Institution - 0238 y 1 centro(s) más | 2015-08-05 – 2024-10-25 |
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | Administradora Country S.A. · Fundación Oftalmológica de Santander - FOSCAL · Hospital Pablo Tobón Uribe y 1 centro(s) más | 2015-10-29 – 2024-01-29 |
| [NCT03976323](https://clinicaltrials.gov/study/NCT03976323) | Study of Pembrolizumab With Maintenance Olaparib or Maintenance Pemetrexed in First-line (1L) Metastatic Nonsquamous Non-Small-Cell Lung Cancer (NSCLC… | Phase 3 | Completed | 1003 | Fundacion Colombiana de Cancerologia Clinica Vida ( Site 0604) · Clinica de la Costa S.A.S. ( Site 0608) · Administradora Country S.A. ( Site 0603) y 1 centro(s) más | 2019-06-28 – 2026-01-30 |
| [NCT06561386](https://clinicaltrials.gov/study/NCT06561386) | A Study to Compare the Efficacy of Nivolumab and Relatlimab Plus Chemotherapy vs Pembrolizumab Plus Chemotherapy for Stage IV/Recurrent Non-squamous N… | Phase 3 | Recruiting | 1000 | Instituto de Cancerología · Local Institution - 0418 · Hospital Universitario San Ignacio y 3 centro(s) más | 2024-10-07 – 2032-08-04 |
| [NCT05226598](https://clinicaltrials.gov/study/NCT05226598) | Study of Pembrolizumab/Vibostolimab Coformulation (MK-7684A) in Combination With Chemotherapy Versus Pembrolizumab Plus Chemotherapy in Participants W… | Phase 3 | Terminated | 739 | Fundación Colombiana de Cancerología Clínica Vida ( Site 0603) · Administradora Country S.A. - Clinica del Country ( Site 0601) · Sociedad De Oncologia Y Hematologia Del Cesar ( Site 0606) y 2 centro(s) más | 2022-03-24 – 2026-01-09 |
| [NCT00806819](https://clinicaltrials.gov/study/NCT00806819) | Lume Lung 2 : BIBF 1120 Plus Pemetrexed Compared to Placebo Plus Pemetrexed in 2nd Line Nonsquamous NSCLC | Phase 3 | Completed | 718 | Boehringer Ingelheim Investigational Site | 2008-12 – 2015-12 |
| [NCT03088540](https://clinicaltrials.gov/study/NCT03088540) | Study of REGN 2810 Compared to Platinum-Based Chemotherapies in Participants With Metastatic Non-Small Cell Lung Cancer (NSCLC) | Phase 3 | Completed | 712 | Clinical Study Site | 2017-05-29 – 2025-04-18 |
| [NCT00418886](https://clinicaltrials.gov/study/NCT00418886) | Efficacy Study Comparing ZD6474 in Combination With Pemetrexed and Pemetrexed Alone in 2nd Line NSCLC Patients | Phase 3 | Completed | 698 | Research Site | 2007-01 – 2023-02-14 |
| [NCT06459180](https://clinicaltrials.gov/study/NCT06459180) | A Study to Compare Sacituzumab Tirumotecan (MK-2870) Monotherapy Versus Treatment of Physician's Choice as Second-line Treatment for Participants With… | Phase 3 | Active Not Recruiting | 686 | FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 0403) · Sociedad De Oncología y Hematología Del Cesar SAS-Oncology ( Site 0401) · Instituto Nacional De Cancerologia-Oncología Clínica ( Site 0404) y 3 centro(s) más | 2024-07-24 – 2028-06-15 |
| [NCT06623422](https://clinicaltrials.gov/study/NCT06623422) | A Study of Pembrolizumab (MK-3475) With or Without Intismeran Autogene (V940) in Participants With Non-small Cell Lung Cancer (V940-009/INTerpath-009) | Phase 3 | Recruiting | 680 | FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 2603) · Hospital Universitario San Ignacio ( Site 2610) · Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia ( Site 2604) y 3 centro(s) más | 2024-10-21 – 2038-01-26 |
| [NCT07190248](https://clinicaltrials.gov/study/NCT07190248) | A Clinical Study of Calderasib (MK-1084) and Other Treatments for Participants With Non-Small Cell Lung Cancer (MK-1084-007/KANDLELIT-007) | Phase 3 | Recruiting | 675 | Promotora Médica Las Américas S.A. ( Site 0608) · Hospital Universitario San Ignacio ( Site 0604) · Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia ( Site 0607) | 2025-10-08 – 2032-08-06 |
| [NCT03631199](https://clinicaltrials.gov/study/NCT03631199) | Study of Efficacy and Safety of Pembrolizumab Plus Platinum-based Doublet Chemotherapy With or Without Canakinumab in Previously Untreated Locally Adv… | Phase 3 | Terminated | 673 | Novartis Investigative Site | 2018-12-21 – 2026-01-26 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 19 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-pemetrexed-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20072986 | PEXITAZ100 | POLVO LIOFILIZADO | PEMETREXED | Vigente |
| 20108592 | REVOTRAIN 100 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | PEMETREXED | Vigente |
| 20127801 | PLEUREX | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | PEMETREXED | Vigente |
| 20142738 | PEMETA®100 MG POLVO LIOFILIZADO | POLVO LIOFILIZADO | PEMETREXED | Vigente |
| 20142739 | PEMETA®500 MG POLVO LIOFILIZADO | POLVO LIOFILIZADO | PEMETREXED | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antimetabolito, clase antifolato) |
| Riesgo de Mielosupresión | Alto. Los datos de seguridad asocian el fármaco con neutropenia, trombocitopenia, agranulocitosis y anemia |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función renal y hepática |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-pemetrexed-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Pemetrexed los datos contienen 7 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO | 3 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 3 |
| Titular del registro | HETERO LABS LIMITED | 2 |
| Titular del registro | SUN PHARMACEUTICAL INDUSTRIES LTD. | 1 |
| Titular del registro | HB HUMAN BIOSCIENCE S.A.S. | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Descripción ATC | PEMETREXED | 6 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-pemetrexed-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no son texto de prospecto):** enfermedad renal, función renal deteriorada, piouréter, trombocitopenia, neutropenia, agranulocitosis y anemia (incluida la macrocítica).
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Las 20 primeras son de nivel moderado e incluyen:
  - Antiácidos H2: famotidina, ranitidina, cimetidina.
  - Metformina.
  - Anfotericina B, en sus distintas formulaciones.
  - Aminoglucósidos y glucopéptidos: kanamicina, neomicina, vancomicina.
  - Polimixina B.
  - Salicilatos y derivados: ácido acetilsalicílico, mesalazina, balsalazida, olsalazina.
  - Amoxicilina, levofloxacino y sapropterina.

<!-- review:begin co-lic-20261105-pemetrexed-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Actualmente no hay registros vigentes en Colombia; los dos registros existentes están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pemetrexed-1 -->

  Muchas de estas interacciones se relacionan con la eliminación renal de pemetrexed. Se recomienda revisar especialmente los AINE.

No se dispone del texto de advertencias del prospecto de INVIMA. Consultar el prospecto para la información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Pemetrexed + platino es el estándar en mesotelioma pleural, con respaldo de un ensayo de Fase 3. Su extrapolación al mesotelioma peritoneal cuenta con estudios de Fase 2, series retrospectivas y varios ensayos en curso. Sin embargo, no hay un ensayo de Fase 3 específico para el peritoneo.

<!-- review:begin co-lic-20261105-pemetrexed-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, no hay un ensayo de Fase 3 específico para el peritoneo, y las dos licencias colombianas están canceladas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pemetrexed-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones).
- Confirmar la disponibilidad actual de pemetrexed en Colombia.
- Esperar resultados de los ensayos peritoneales en curso (NCT05001880, NCT06543069) o datos específicos de peritoneo.
- Aplicar medidas de protección: suplementación con ácido fólico y vitamina B12, control de la función renal, revisión de interacciones (en particular con AINE) y seguimiento hematológico.
- Datos detallados del mecanismo de acción desde DrugBank.

<!-- review:begin co-lic-20261105-pemetrexed-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la disponibilidad actual de pemetrexed en Colombia, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pemetrexed-3 -->

**Nota sobre otras indicaciones predichas:**
- **Mesotelioma pleural** (nivel L1) y **mesotelioma pleural epitelioide** (L1) tienen evidencia más sólida, incluidos ECA de Fase 3 (por ejemplo, Vogelzang 2003 y MAPS). Esto corresponde a una indicación ya establecida, no a un reposicionamiento novedoso.
- Los subtipos sarcomatoide y bifásico (L2) tienen evidencia a nivel de subgrupo.
- **Cáncer de pericardio** (L4) se apoya solo en reportes de casos.
- Para el **tumor adenomatoide pleural**, el **mesotelioma papilar bien diferenciado**, el **mesotelioma linfohistiocitoide** y la **iminoglicinuria**, el respaldo es débil o inexistente. La recomendación es Hold, y en la iminoglicinuria no hay fundamento mecanístico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Actualmente no hay registros vigentes en Colombia; los dos registros existentes están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y las dos licencias colombianas están canceladas" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

