---
layout: default
title: Cefazolin
parent: Solo Predicción del Modelo (L5)
nav_order: 142
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Cefazolin: nueva indicación predicha, Otitis media infecciosa (nivel de evidencia L5). Indicación original: CEFAZOLINA"
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
---

# Cefazolin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Cefazolina: De Indicación Registrada No Especificada a Otitis Media Infecciosa
{: .text-alpha }

## Resumen en Una Frase

Cefazolina es una cefalosporina de primera generación, de uso parenteral, cuyo registro sanitario en Colombia no detalla una indicación específica (solo figura el nombre del producto).
El modelo TxGNN predice que podría ser efectiva para **otitis media infecciosa**, pero actualmente **no hay ensayos clínicos registrados** y solo **2 publicaciones** indirectas respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFAZOLINA (el registro sanitario no especifica una indicación clínica) |
| Nueva Indicación Predicha | Otitis media infecciosa |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cefazolin (traducción no oficial): «Cefazolina es un fármaco antibacteriano. […] Cefazolina es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana.» Texto original en inglés: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), versión del 2026-08-31; consultado el 2026-11-19). Según la información conocida, cefazolina es una cefalosporina de primera generación que inhibe la síntesis de la pared celular bacteriana y tiene actividad contra bacterias grampositivas, como estreptococos y *Staphylococcus aureus* sensible a meticilina.

Algunos de estos microorganismos participan en la otitis media bacteriana, lo que da un vínculo mecanístico plausible con la nueva indicación. Sin embargo, la cobertura frente a los patógenos más frecuentes de la otitis media (*H. influenzae*, *M. catarrhalis*) es limitada, y el fármaco solo se administra por vía parenteral, lo que reduce su utilidad práctica en una enfermedad que normalmente se trata con antibióticos orales.

La predicción también se extiende a otras formas de otitis media (crónica, supurativa, no supurativa, alérgica) y a bronquitis. Las formas no infecciosas (alérgica) o a menudo no bacterianas (no supurativa, bronquitis viral) tienen un respaldo biológico débil, y es probable que parte de la predicción refleje similitudes que el modelo TxGNN (aprendizaje profundo) aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Reporte de caso | Ann Otol Rhinol Laryngol | Terapia empírica con ceftazidima-cefazolina en síndrome de Gradenigo pediátrico (complicación de otitis media aguda); evidencia indirecta y no controlada |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Revisión | Clinical Pharmacy | Manejo del síndrome de Stevens-Johnson; menciona otitis media solo como contexto y no es relevante para esta indicación |

**Nota sobre indicaciones relacionadas:** la única comparación humana controlada es un estudio de 1982 en otitis media supurativa (cefmetazol vs. cefazolina, 172 pacientes evaluables, [6752467](https://pubmed.ncbi.nlm.nih.gov/6752467/)), donde cefazolina fue el comparador y no el fármaco en estudio. El resto de la literatura corresponde a series veterinarias, estudios de sensibilidad bacteriana o estudios de otros fármacos.

---

<!-- review:begin co-lt-20261225-cefazolin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Cefazolin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00108433](https://clinicaltrials.gov/study/NCT00108433) | Linezolid in the Treatment of Hemodialysis Patients With Catheter-Related Gram-Positive Bloodstream Infections | Phase 3 | Terminated | 61 | Pfizer Investigational Site | 2005-09 – 2006-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-cefazolin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20057250 | CEFAZOLINA 1.0 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFAZOLINA | Vigente |
| 20125214 | ZOLIBIOS 1 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFAZOLINA | Vigente |
| 20129942 | CEFAZOLINA SÓDICA 1 G / VIAL POLVO PARA RECONSTITUIR A SOLUCIÓN INYECTABLE | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFAZOLINA | Vigente |
| 20152146 | CEFAZOLINA 1 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFAZOLINA | Vigente |
| 20160166 | CEFAZOLINA 1G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFAZOLINA | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-cefazolin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cefazolin los datos contienen 8 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 8 |
| Titular del registro | NCPC HEBEI HUANIM PHARMACEUTICAL CO LTD | 1 |
| Titular del registro | BIOSELECT S.A.C.I. | 1 |
| Titular del registro | ANTIBIOTICOS DA COLOMBIA S.A.S | 1 |
| Titular del registro | FARMALOGICA S.A. | 1 |
| Titular del registro | NORSTRAY NUART S.A.S | 1 |
| Titular del registro | VICARFARMACEUTICA S.A. | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | CEFAZOLINA | 8 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 8 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cefazolin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto de prospecto): enfermedad de la coagulación sanguínea, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal y deficiencia congénita de protrombina.
- **Interacciones farmacológicas** (100 interacciones registradas; las de nivel moderado son las más relevantes): kanamicina, neomicina, estreptomicina (aminoglucósidos) y ácido picosulfúrico. Otras interacciones de nivel desconocido incluyen anfotericina B, ácido acetilsalicílico, amoxicilina, metformina y omeprazol, entre otras.

No se dispone de advertencias ni contraindicaciones del prospecto de INVIMA; consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Además, la limitada cobertura de los patógenos típicos de la otitis media y la vía exclusivamente parenteral restan valor práctico a la predicción.

<!-- review:begin co-lic-20261105-cefazolin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La evidencia es de nivel L4: no hay ensayos clínicos, la literatura es antigua, indirecta o veterinaria, y el único producto registrado en Colombia está cancelado. Además, la limitada cobertura de los patógenos típicos de la otitis media y la vía exclusivamente parenteral restan valor práctico a la predicción." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cefazolin-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA (advertencias y contraindicaciones), actualmente un vacío bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar sistemáticamente la evidencia moderna sobre cefazolina en otitis media y sus complicaciones (por ejemplo, mastoiditis o síndrome de Gradenigo).
- Evaluar la compatibilidad de vías de administración y el valor frente a las alternativas orales estándar.
- Aclarar la situación regulatoria.
- Considerar priorizar otras indicaciones con mayor plausibilidad biológica, ya que las formas alérgica y no supurativa carecen de respaldo.

<!-- review:begin co-lic-20261105-cefazolin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que el único registro sanitario está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cefazolin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "La evidencia es de nivel L4: no hay ensayos clínicos, la literatura es antigua, indirecta o veterinaria, y el único producto registrado en C" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro sanitario está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

