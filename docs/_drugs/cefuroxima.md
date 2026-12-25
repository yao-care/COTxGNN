---
layout: default
title: Cefuroxima
parent: Solo Predicción del Modelo (L5)
nav_order: 170
evidence_level: L5
indication_count: 8
drugbank_id: DB01112
monitor_inn: "Cefuroxime"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "Peptostreptococcus infectious disease", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-22
description: "Cefuroxima: nueva indicación predicha, Hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: CEFUROXIMA"
---

# Cefuroxima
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

## Cefuroxima: Hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Cefuroxima es una cefalosporina de segunda generación, un antibiótico que inhibe la síntesis de la pared celular bacteriana.
El modelo TxGNN predice que podría ser efectivo para **Hiperamilasemia (hyperamylasemia)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFUROXIMA |
| Nueva Indicación Predicha | Hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cefuroxima (traducción no oficial): «La cefuroxima es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. La cefuroxima tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Cefuroxime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefuroxime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c), versión del 2025-03-27; consultado el 2026-12-21). Por conocimiento general, cefuroxima es una cefalosporina de segunda generación que actúa contra bacterias al inhibir la formación de su pared celular.

La hiperamilasemia es un hallazgo de laboratorio (elevación de la amilasa en sangre) y no una enfermedad infecciosa que un antibiótico deba tratar. No se identifica un vínculo mecanístico plausible entre la acción antibacteriana de cefuroxima y esta condición.

El puntaje alto de TxGNN (0,9976) es solo una predicción computacional, probablemente reflejo de asociaciones a nivel de red y no de biología demostrada. Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20006926 | ZINNAT® TABLETAS 500 MG | TABLETA | CEFUROXIMA | Vigente |
| 20099285 | CEFUROXIMA AXETIL TABLETAS 500 MG. | TABLETA CUBIERTA CON PELICULA | CEFUROXIMA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Ambos registros corresponden a productos de un solo principio activo y se encuentran vigentes. El texto de indicación registrado se limita al nombre del principio activo.

<!-- review:begin co-lf-20261225-cefuroxima-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Cefuroxima los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | SANDOZ GMBH MANUFACTURING SITE BIOTECHNOLOGY DRUG SUBSTANCE KUNDL (BT DSK) | 1 |
| Titular del registro | ALKEMLABORATORIES LTD | 1 |
| Descripción ATC | CEFUROXIMA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-cefuroxima-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados para este informe no se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe evidencia clínica ni bibliográfica que estudie la hiperamilasemia con cefuroxima, y no hay un mecanismo plausible que sustente la predicción. El puntaje del modelo por sí solo no basta para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de cefuroxima
- Advertencias y contraindicaciones del prospecto aprobado por INVIMA
- Estudios preclínicos o clínicos que evalúen directamente la hiperamilasemia
- Evaluación de si la hiperamilasemia, al ser un hallazgo de laboratorio, constituye un objetivo terapéutico válido

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

