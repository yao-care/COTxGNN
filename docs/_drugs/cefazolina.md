---
layout: default
title: Cefazolina
parent: Solo Predicción del Modelo (L5)
nav_order: 166
evidence_level: L5
indication_count: 8
drugbank_id: DB01327
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-12-22
description: "Cefazolina: nueva indicación predicha, Otitis media infecciosa (infectious otitis media) (nivel de evidencia L5). Indicación original: CEFAZOLINA"
---

# Cefazolina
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

## Cefazolina: Otitis media infecciosa (infectious otitis media)
{: .text-alpha }

## Resumen en Una Frase

La cefazolina es un antibiótico de la clase de las cefalosporinas de primera generación.
El modelo TxGNN predice que podría ser efectiva para la **otitis media infecciosa (infectious otitis media)**.
Para esta indicación no se identificaron ensayos clínicos, y ninguna de las **2 publicaciones** recopiladas demuestra la eficacia de la cefazolina en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFAZOLINA |
| Nueva Indicación Predicha | Otitis media infecciosa (infectious otitis media) |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cefazolina (traducción no oficial): «Cefazolina es un fármaco antibacteriano. […] Cefazolina es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana.» Texto original en inglés: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), versión del 2026-08-31; consultado el 2026-12-21). Según el conocimiento farmacológico general, la cefazolina inhibe la síntesis de la pared celular bacteriana y es activa contra estreptococos y *Staphylococcus aureus* sensible a meticilina. Por ello, podría tener efecto en las otitis causadas por estas bacterias.

La plausibilidad es, sin embargo, limitada:

- Tiene poca actividad contra *Haemophilus influenzae* y *Moraxella catarrhalis*, dos patógenos importantes de la otitis media.
- Su actividad contra neumococos resistentes a penicilina no es fiable.
- Los productos disponibles son inyectables, lo que restringe su uso práctico en una enfermedad que a menudo se trata de forma ambulatoria.

En conjunto, es una opción débil como tratamiento empírico.

El modelo también predice, por separado, la otitis media supurativa. Para ella existe un [estudio comparativo de 1982](https://pubmed.ncbi.nlm.nih.gov/6752467/) entre cefmetazol y cefazolina, con 172 pacientes analizados para eficacia (90 con cefazolina). El fragmento disponible no permite conocer los resultados ni confirmar el diseño, y los patrones de resistencia han cambiado desde entonces. Es una pista que merece revisión a texto completo, pero no modifica el nivel de evidencia asignado a la indicación principal.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Reporte de caso (inferido del título) | The Annals of Otology, Rhinology, and Laryngology | Tratamiento empírico con ceftazidima y cefazolina en el síndrome de Gradenigo pediátrico, una complicación rara de la otitis media aguda. Al ser una combinación, el efecto no puede atribuirse solo a la cefazolina. |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Reporte de caso y revisión | Clinical Pharmacy | Trata sobre el manejo del síndrome de Stevens-Johnson en una niña que había tenido otitis media. El fragmento disponible no muestra relación con la eficacia de la cefazolina. |

<!-- review:begin co-lt-20261225-cefazolina-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Cefazolina como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00108433](https://clinicaltrials.gov/study/NCT00108433) | Linezolid in the Treatment of Hemodialysis Patients With Catheter-Related Gram-Positive Bloodstream Infections | Phase 3 | Terminated | 61 | Pfizer Investigational Site | 2005-09 – 2006-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-cefazolina-1 -->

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

La cefazolina está comercializada en Colombia como producto de un solo principio activo, con registros vigentes. La forma farmacéutica es polvo estéril para reconstituir a solución inyectable.

<!-- review:begin co-lf-20261225-cefazolina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cefazolina los datos contienen 8 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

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

<!-- review:end co-lf-20261225-cefazolina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es alto, pero no hay ensayos clínicos ni estudios que evalúen directamente la cefazolina en la otitis media infecciosa como tal. Además, su cobertura deja fuera patógenos importantes de esta enfermedad.

**Para avanzar se necesita:**
- Revisar a texto completo el estudio comparativo de 1982 en otitis media supurativa: diseño, resultados y papel de la cefazolina.
- Obtener el prospecto aprobado por INVIMA, con sus advertencias y contraindicaciones, antes de cualquier evaluación de seguridad.
- Completar los datos del mecanismo de acción.
- Revisar datos actuales de sensibilidad de los patógenos de la otitis media en Colombia.
- Delimitar una población concreta, por ejemplo infecciones confirmadas por microorganismos sensibles que requieran tratamiento parenteral.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

