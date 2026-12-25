---
layout: default
title: Ramucirumab
parent: Solo Predicción del Modelo (L5)
nav_order: 547
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ramucirumab: nueva indicación predicha, Adenocarcinoma del ligamento uterino (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo indica \"RAMUCI…"
monitor_inn: "RAMUCIRUMAB"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament clear cell adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
---

# Ramucirumab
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

## Ramucirumab: De Indicación No Especificada en el Registro a Adenocarcinoma del Ligamento Uterino
{: .text-alpha }

## Resumen en Una Frase

Ramucirumab es un anticuerpo monoclonal que figura en los datos del INVIMA como CYRAMZA®, cuyo registro sanitario en Colombia no detalla la indicación original (solo repite el nombre del principio activo).
El modelo TxGNN predice que podría ser efectivo para **adenocarcinoma del ligamento uterino**, con un puntaje muy alto.
Actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección, por lo que la evidencia se limita a la predicción del modelo.

<!-- review:begin co-lic-20261201s-ramucirumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ramucirumab es un anticuerpo monoclonal comercializado como CYRAMZA®, cuyo registro sanitario en Colombia no detalla la indicación original (solo repite el nombre del principio activo)." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-ramucirumab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "RAMUCIRUMAB") |
| Nueva Indicación Predicha | Adenocarcinoma del ligamento uterino |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen el mecanismo de acción detallado. Según el conocimiento general (no proveniente de los datos suministrados), ramucirumab es un antagonista del receptor 2 del factor de crecimiento endotelial vascular (VEGFR-2). Al bloquear esta vía se inhibe la angiogénesis, un proceso del que dependen muchos tumores sólidos para crecer.

Los adenocarcinomas de origen ginecológico pueden depender de la señalización VEGF, por lo que existe una justificación teórica para el bloqueo de VEGFR-2. Sin embargo, esta relación se basa únicamente en el puntaje alto de TxGNN y en conocimiento general: no se suministraron ensayos ni literatura para esta indicación, y la similitud con la indicación original no pudo evaluarse porque esta no está detallada.

### Otras indicaciones predichas (todas con evidencia L5 y recomendación Hold)

| Posición | Enfermedad predicha | Puntaje TxGNN |
|------|------|------|
| 2 | Carcinoma endocervical | 0.9995 |
| 3 | Carcinoma adenoide quístico del cuello uterino | 0.9995 |
| 4 | Adenocarcinoma seroso del ligamento uterino | 0.9994 |
| 5 | Adenocarcinoma mucinoso cervical, variante de células en anillo de sello | 0.9994 |
| 6 | Carcinoma adenoescamoso cervical, variante de células vítreas | 0.9994 |
| 7 | Adenocarcinoma endometrioide del ligamento uterino | 0.9994 |
| 8 | Adenocarcinoma de células claras del ligamento uterino | 0.9994 |
| 9 | Adenocarcinoma mucinoso del ligamento uterino | 0.9994 |
| 10 | Adenocarcinoma mucinoso cervical, variante intestinal | 0.9994 |

Todas comparten la misma limitación: justificación mecanística teórica sin estudios de respaldo en los datos compilados.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-ramucirumab-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ramucirumab como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00917384](https://clinicaltrials.gov/study/NCT00917384) | Study of IMC-1121B (Ramucirumab) With Best Supportive Care in Participants With Gastric Cancer and Adenocarcinoma | Phase 3 | Completed | 355 | ImClone Investigational Site | 2009-08 – 2015-12 |
| [NCT03704077](https://clinicaltrials.gov/study/NCT03704077) | An Investigational Immuno-therapy Study of Relatlimab Plus Nivolumab Compared to Various Standard-of-Care Therapies in Previously Treated Participants… | Phase 2 | Withdrawn | 0 | Local Institution | 2019-10-31 – 2024-09-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ramucirumab-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20111011 | CYRAMZA® | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | RAMUCIRUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (anticuerpo monoclonal anti-VEGFR-2), según conocimiento general |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; en general, presión arterial, proteinuria y hemograma |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-ramucirumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ramucirumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Titular del registro | ELI LILLY & COMPANY | 1 |
| Descripción ATC | RAMUCIRUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ramucirumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones; se muestran las 20 primeras de la consulta. Las de nivel **mayor** incluyen:
  - Ácido acetilsalicílico
  - Deferasirox
  - Ibritumomab tiuxetán
  - Tositumomab (con y sin I-131)
  - Anticoagulantes y antiagregantes: abciximab, alteplasa, antitrombina III humana, apixabán, betrixabán, bivalirudina, cangrelor, caplacizumab, cilostazol, clopidogrel, dalteparina y defibrótido

  Las de nivel **moderado** incluyen dexfenfluramina, fenfluramina y sibutramina. En conjunto, predominan las interacciones relacionadas con el riesgo de sangrado.

No se dispone de advertencias ni contraindicaciones del prospecto en los datos compilados; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje de TxGNN (nivel L5), sin ensayos clínicos ni literatura. Además, faltan datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-ramucirumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y faltan datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ramucirumab-1 -->

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de INVIMA para obtener advertencias y contraindicaciones (brecha bloqueante)
- Confirmar el mecanismo de acción desde DrugBank
- Aclarar la indicación original aprobada y el motivo de la cancelación del registro
- Buscar estudios preclínicos, ensayos clínicos y literatura para la indicación predicha
- Evaluar la compatibilidad de la vía de administración (infusión intravenosa) y la similitud con la indicación original
- Revisar el riesgo hemorrágico por las interacciones mayores con anticoagulantes y antiagregantes

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado como CYRAMZA®“ → figura en los datos del INVIMA como CYRAMZA® | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

