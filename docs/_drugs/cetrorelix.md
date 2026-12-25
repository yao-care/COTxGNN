---
layout: default
title: Cetrorelix
parent: Solo Predicción del Modelo (L5)
nav_order: 148
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cetrorelix: nueva indicación predicha, Hipertricosis (nivel de evidencia L5). Indicación original: Cetrorelix"
monitor_inn: "cetrorelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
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

## Cetrorelix: De Inhibición del Pico Prematuro de LH a Hipertricosis
{: .text-alpha }

## Resumen en Una Frase

Cetrorelix es un antagonista del receptor de GnRH, utilizado para inhibir los picos prematuros de hormona luteinizante (LH) en mujeres sometidas a estimulación ovárica controlada como parte de un tratamiento de fertilidad.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Cetrorelix (el registro sanitario solo indica el nombre del principio activo; el uso clínico conocido es la inhibición de picos prematuros de LH en estimulación ovárica controlada) |
| Nueva Indicación Predicha | Hipertricosis |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cetrorelix (traducción no oficial): «La GnRH induce la producción y la liberación de la hormona luteinizante (LH) y de la hormona foliculoestimulante (FSH) por parte de las células gonadotropas de la adenohipófisis. Debido a una retroalimentación positiva del estradiol (E2) a mitad del ciclo, la liberación de GnRH se incrementa, lo que da lugar a un pico de LH.» Texto original en inglés: "GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge." ([DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79), versión del 2025-09-22; consultado el 2026-11-19). Según la información farmacológica conocida, cetrorelix es un antagonista del receptor GnRH₁ (gen GNRHR) que suprime la liberación de LH y FSH y, en consecuencia, reduce las hormonas sexuales posteriores.

La supresión androgénica podría influir en el hirsutismo dependiente de andrógenos. Sin embargo, la hipertricosis suele ser independiente de los andrógenos, por lo que el vínculo mecanístico es débil. El puntaje muy alto (0.9998) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no cuenta con respaldo clínico ni bibliográfico.

Otras predicciones del modelo muestran el mismo patrón: varias corresponden a síndromes congénitos o de desarrollo (síndrome de Ambras, anomalías del tallo piloso, tricomegalia familiar, malformación de Dandy-Walker, síndromes con componente dental/periodontal) sin relación biológica clara con el bloqueo de GnRH, y probablemente reflejan similitudes que el modelo TxGNN (deep learning) aprendió entre enfermedades relacionadas, no evidencia biológica. Las más afines a la farmacología de cetrorelix son la **pubertad precoz central** (el bloqueo del receptor de GnRH es mecanísticamente coherente, aunque el tratamiento estándar usa agonistas y la formulación de acción corta limita su practicidad) y la **pubertad precoz familiar limitada al varón** (el mecanismo, basado en mutaciones activadoras de LHCGR, sugiere que no habría beneficio). Ambas están clasificadas como "pregunta de investigación".

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908844 | CETROTIDE® 0.25MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CETRORELIX | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-cetrorelix-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cetrorelix los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | MERCK S.A. | 1 |
| Descripción ATC | CETRORELIX | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cetrorelix-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas**: la consulta se completó y solo devolvió información farmacológica de blanco (receptor GnRH₁, humano), no interacciones con otros fármacos.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipertricosis tiene un puntaje alto en el modelo, pero carece de ensayos clínicos y literatura (nivel L5), y el vínculo mecanístico es débil.

<!-- review:begin co-lic-20261105-cetrorelix-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para hipertricosis tiene un puntaje alto en el modelo, pero carece de ensayos clínicos y literatura (nivel L5), y el vínculo mecanístico es débil. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cetrorelix-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente un vacío bloqueante para la evaluación de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Revisar la literatura preclínica y clínica sobre antagonistas de GnRH en trastornos de pilosidad
- Considerar priorizar la pubertad precoz central como hipótesis más coherente mecanísticamente, evaluando su viabilidad frente a los agonistas estándar
- Evaluar la compatibilidad de la vía de administración y la situación regulatoria en Colombia

<!-- review:begin co-lic-20261105-cetrorelix-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la compatibilidad de la vía de administración y la situación regulatoria en Colombia, dado que el producto está cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-cetrorelix-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el producto está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

