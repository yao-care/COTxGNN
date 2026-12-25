---
layout: default
title: Amikacin
parent: Solo Predicción del Modelo (L5)
nav_order: 47
evidence_level: L5
indication_count: 10
monitor_inn: "amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
last_modified_at: 2026-11-24
description: "Amikacin: nueva indicación predicha, fiebre paratifoidea (paratyphoid fever) (nivel de evidencia L5). Indicación original: AMIKACINA"
---

# Amikacin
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

## Amikacina: antibiótico aminoglucósido → fiebre paratifoidea (paratyphoid fever)
{: .text-alpha }

## Resumen en Una Frase

Amikacina es un antibiótico aminoglucósido de amplio espectro contra bacterias Gram negativas, disponible en Colombia como solución inyectable.
El modelo TxGNN predice que podría ser útil para **fiebre paratifoidea (paratyphoid fever)**, pero no hay ensayos clínicos y solo 8 publicaciones, casi todas epidemiológicas o de antibiogramas, sin evidencia directa de eficacia.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | AMIKACINA |
| Nueva Indicación Predicha | fiebre paratifoidea (paratyphoid fever) |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amikacin (traducción no oficial): «La amikacina, un aminoglucósido, se une al ribosoma procariota e inhibe la síntesis de proteínas en las bacterias sensibles. Es bactericida in vitro frente a bacterias grampositivas y gramnegativas.» Texto original en inglés: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), versión del 2026-07-27; consultado el 2026-11-19). Por su clase, amikacina inhibe la síntesis de proteínas bacterianas y tiene actividad amplia contra bacilos Gram negativos. *Salmonella paratyphi*, causante de la fiebre paratifoidea, es un bacilo Gram negativo, así que una actividad in vitro es biológicamente plausible.

Sin embargo, el vínculo clínico es débil. *Salmonella* vive dentro de los macrófagos y los aminoglucósidos penetran mal en las células, por lo que no son fiables en la fiebre entérica. Los tratamientos preferidos son las fluoroquinolonas, la azitromicina y las cefalosporinas de tercera generación.

La literatura recuperada es sobre todo de epidemiología y sensibilidad antibiótica. Solo un reporte de caso describe el uso de amikacina en una infección por *S. paratyphi* B, y lo hace dentro de un esquema combinado. El puntaje del modelo es una predicción computacional, no una demostración de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Reporte de caso | Pediatric Hematology and Oncology | Niño de 9 años con leucemia linfoblástica aguda y colecistitis acalculosa por *S. paratyphi* B, tratado con éxito con cefepima, amikacina y factor estimulante de colonias de granulocitos. |
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Cohorte | Mikrobiyoloji Bülteni | Tratamiento y antibiogramas de 48 pacientes pediátricos con infección por paratifoidea B resistente al tratamiento clásico (ampicilina, cloranfenicol, cotrimoxazol). |
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Cohorte | The New Microbiologica | Ocurrencia de *S. typhi* y *S. paratyphi* en casos de diarrea en Jordania entre 1988 y 2000. |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Revisión | Medical Journal, Armed Forces India | Sensibilidad de *S. typhi* y *S. paratyphi* A en 45 casos de fiebre entérica en el norte de la India; reaparición de la sensibilidad al cloranfenicol. |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Cohorte | Journal of the Indian Medical Association | Estudio clínico y microbiológico de 145 niños con fiebre entérica y sus patrones de sensibilidad antibiótica. |
| [8354556](https://pubmed.ncbi.nlm.nih.gov/8354556/) | 1993 | Cohorte | Indian Journal of Pathology & Microbiology | 280 cepas de *S. typhi* en Ludhiana; las cepas multirresistentes siguieron siendo sensibles a aminoglucósidos y ciprofloxacino. |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Cohorte | JNMA (Nepal) | Frecuencia de aislamientos en hemocultivos y sus antibiogramas en un hospital docente. |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Cohorte | Pakistan Journal of Biological Sciences | Aislamiento e identificación de *S. paratyphi* en pacientes con fiebre entérica en Quetta. |

<!-- review:begin co-lt-20261225-amikacin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Amikacin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01799993](https://clinicaltrials.gov/study/NCT01799993) | Inhaled Amikacin Solution BAY41-6551 as Adjunctive Therapy in the Treatment of Gram-Negative Pneumonia | Phase 3 | Completed | 725 | Barranquilla · Cali | 2013-04-13 – 2017-04-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-amikacin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908236 | AMIKACINA 500 MG/2ML | SOLUCION INYECTABLE | AMIKACINA | Vigente |
| 19908237 | AMIKACINA 100 MG / 2 ML | SOLUCION INYECTABLE | AMIKACINA | Vigente |
| 19929230 | AMIKACINA DE 500 MG POR 2 ML | SOLUCION INYECTABLE | AMIKACINA | Vigente |
| 20207236 | DELTKACINA ® INYECTABLE 500 MG/2ML | SOLUCION INYECTABLE | AMIKACINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-amikacin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Los registros disponibles pueden estar incompletos. La tabla detallada de registros sanitarios la añade el programa a partir de los datos de licencia." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. También se eliminó la frase según la cual la tabla detallada de registros sanitarios se añadiría por separado: la tabla ya está en esta sección. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-amikacin-1 -->

Según los registros sanitarios locales, el estado de mercado de amikacina en Colombia es **Comercializado**. El producto está registrado como solución inyectable (concentración 500 mg/2 ml).

<!-- review:begin co-lf-20261225-amikacin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Amikacin los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Titular del registro | VITALIS S.A.C.I. | 2 |
| Titular del registro | LABORATORIOS SANDERSON S.A. | 1 |
| Titular del registro | LABORATORIOS DELTA S.A.S. | 1 |
| Descripción ATC | AMIKACINA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-amikacin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 212 interacciones potenciales. Las más relevantes son:
  - **Mayores**: sulfato de magnesio y manitol.
  - **Moderadas**: otros aminoglucósidos (kanamicina, neomicina), anfotericina B (varias formulaciones), ácido acetilsalicílico, mesalazina, balsalazida, olsalazina, exenatida e inhibidores de la bomba de protones (omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos, la literatura es principalmente epidemiológica o de antibiogramas, y solo un reporte de caso menciona amikacina dentro de un esquema combinado. Además, la mala penetración intracelular de los aminoglucósidos y la existencia de alternativas eficaces (fluoroquinolonas, azitromicina, cefalosporinas de tercera generación) hacen poco favorable la relación riesgo-beneficio.

**Para avanzar se necesita:**
- Evidencia clínica directa de eficacia de amikacina en fiebre paratifoidea (estudios comparativos frente a los tratamientos de referencia).
- Datos de actividad intracelular y farmacocinética en tejidos relevantes.
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) para el análisis de seguridad.
- Análisis del perfil de riesgo (nefrotoxicidad y ototoxicidad) y de las interacciones antes de cualquier consideración clínica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-11-24 | Eliminado: "Los registros disponibles pueden estar incompletos. La tabla detallada de registros sanitarios la añade el programa a partir de los datos de licencia." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

