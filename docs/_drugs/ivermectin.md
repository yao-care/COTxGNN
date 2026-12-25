---
layout: default
title: Ivermectin
parent: Solo Predicción del Modelo (L5)
nav_order: 363
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Ivermectin: nueva indicación predicha, Candidiasis vulvovaginal (nivel de evidencia L5). Indicación original: Ivermectina"
monitor_inn: "Ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "congenital candidiasis", "neonatal candidiasis", "candida glabrata", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
---

# Ivermectin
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

## Ivermectina: De Ivermectina (indicación no detallada en el registro) a Candidiasis Vulvovaginal
{: .text-alpha }

## Resumen en Una Frase

Ivermectina es un antiparasitario de uso oral y tópico, comercializado en Colombia en solución oral y crema tópica; el registro sanitario solo consigna el nombre del principio activo como indicación.
El modelo TxGNN predice que podría ser efectivo para **candidiasis vulvovaginal**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ivermectina (el registro INVIMA no detalla la indicación; el uso conocido es antiparasitario) |
| Nueva Indicación Predicha | Candidiasis vulvovaginal |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 17) |
| Número de Registros Sanitarios | 17 (vigentes: 11) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ivermectin (traducción no oficial): «Los estudios in vitro con microsomas hepáticos humanos y enzimas CYP450 recombinantes han demostrado que la ivermectina se metaboliza principalmente por CYP3A4.» Texto original en inglés: "In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4." ([DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd), versión del 2024-09-20; consultado el 2026-11-19). Según la información conocida, la ivermectina actúa sobre los canales de cloruro activados por glutamato de los invertebrados, lo que explica su eficacia antiparasitaria. En humanos, los datos farmacológicos compilados la vinculan con el receptor de glicina, el receptor nicotínico de acetilcolina α7 y los receptores purinérgicos P2X4 y P2X7.

Los hongos carecen de los canales de cloruro activados por glutamato, por lo que no existe un mecanismo antifúngico establecido contra *Candida*. La relación entre la indicación original (infecciones parasitarias) y la nueva (candidiasis vulvovaginal) es débil: ambas son infecciones, pero con agentes y dianas muy distintos.

El puntaje alto de TxGNN (0.9995) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni de eficacia. Las demás predicciones del modelo (candidiasis esofágica, congénita, neonatal e invasiva, vulvovaginitis, VPH anogenital, vaginitis atrófica posmenopáusica) siguen el mismo patrón: sin ensayos y sin mecanismo plausible.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para candidiasis vulvovaginal.

Entre las otras predicciones, las dos publicaciones vinculadas no respaldan eficacia antifúngica. Ambas son reportes de caso sobre usos antiparasitarios:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35835488](https://pubmed.ncbi.nlm.nih.gov/35835488/) | 2022 | Reporte de caso | BMJ Case Reports | Estrongiloidiasis diseminada tras tratamiento prolongado con corticoesteroides; no demuestra actividad contra candidiasis esofágica |
| [10098288](https://pubmed.ncbi.nlm.nih.gov/10098288/) | 1999 | Reporte de caso | Australas J Dermatol | Dos niños inmunocomprometidos con sarna costrosa tratados con éxito con ivermectina oral; uno tenía candidiasis mucocutánea crónica, pero el resultado se refiere a la sarna |

---

<!-- review:begin co-lt-20261225-ivermectin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ivermectin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |
| [NCT04527211](https://clinicaltrials.gov/study/NCT04527211) | Effectiveness and Safety of Ivermectin for the Prevention of Covid-19 Infection in Colombian Health Personnel | Phase 3 | Unknown | 550 | Pontificia Universidad Javeriana | 2020-09-07 – 2020-12-16 |
| [NCT04405843](https://clinicaltrials.gov/study/NCT04405843) | Efficacy of Ivermectin in Adult Patients With Early Stages of COVID-19 (EPIC Trial) | Phase 2/3 | Completed | 476 | Centro de Estudios en Infectología Pediátrica | 2020-07-14 – 2020-12-21 |
| [NCT02236403](https://clinicaltrials.gov/study/NCT02236403) | Treatment of Demodex Blepharitis With Ivermectin Gel 0.1% Plus Metronidazole 1% | Phase 3 | Completed | 60 | Hospital de Engativa | 2014-10 – 2015-01 |
| [NCT04602507](https://clinicaltrials.gov/study/NCT04602507) | Ivermectin in Adults With Severe COVID-19. | Phase 2 | Terminated | 75 | Clinica CES | 2020-12-10 – 2021-12-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 5 registros; la tabla muestra 5, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ivermectin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19938258 | KILOX0.6% GOTAS | SOLUCION ORAL | IVERMECTINA | Vigente |
| 19979253 | IVERMECTINA 0.6% GOTAS | SOLUCION ORAL | IVERMECTINA | Vigente |
| 19980678 | QUANOX | SOLUCION ORAL | IVERMECTINA | Vigente |
| 20002482 | QUANOX LOCION | SOLUCION TOPICA | IVERMECTINA | Vigente |
| 20077686 | IVERBLAS® 0.6% SUSPENSION ORAL | SUSPENSION ORAL | IVERMECTINA | Vigente |

Se muestran 5 de 17 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ivermectin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ivermectin los datos contienen 17 registro(s): 11 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION ORAL | 6 |
| Forma farmacéutica | SOLUCION TOPICA | 2 |
| Forma farmacéutica | CREMA TOPICA | 2 |
| Forma farmacéutica | SUSPENSION ORAL | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | TECNOFAR TQ S.A.S | 1 |
| Titular del registro | INTERPHARM S.A.S. | 1 |
| Titular del registro | LABORATORIOS BLASKOV SAS | 1 |
| Titular del registro | LABORATORIOS REMO S.A.S. | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | IVERMECTINA | 11 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 11 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ivermectin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: loiasis y filariasis.
- **Interacciones farmacológicas / farmacología de dianas**: se identificaron 4 dianas humanas o de modelo animal: receptor de glicina (todos los subtipos), receptor nicotínico de acetilcolina α7, P2X4 (rata) y P2X7. No se dispone de niveles de gravedad.
- Se señalan además preocupaciones sobre la seguridad neonatal, con datos limitados, relevantes para las predicciones de candidiasis congénita y neonatal.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción corresponde únicamente a un modelo computacional (nivel L5), sin ensayos clínicos, sin literatura de apoyo y sin mecanismo antifúngico plausible. Además, el medicamento está comercializado en Colombia con 11 registros sanitarios vigentes, y la información de seguridad del prospecto no está disponible.

**Para avanzar se necesita:**
- Datos de mecanismo de acción detallados (consulta a DrugBank).
- Prospecto de INVIMA con advertencias y contraindicaciones, para el tamizaje de seguridad.
- Estudios preclínicos in vitro de actividad contra *Candida* que justifiquen continuar.
- Aclarar el estado regulatorio y la viabilidad de las vías de administración requeridas (por ejemplo, vaginal o tópica).
- Comparación con terapias ya aprobadas (azoles, equinocandinas), que son eficaces.

<!-- review:begin co-lic-20261105-ivermectin-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Aclarar el estado regulatorio, dado que los 5 registros están cancelados, y la viabilidad de las vías de administración requeridas (por ejemplo, vaginal o tópica)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ivermectin-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «Aclarar el estado regulatorio, dado que los 5 registros está…» → «Aclarar el estado regulatorio y la viabilidad de las vías de…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 5 → 11 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 11 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 5 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

