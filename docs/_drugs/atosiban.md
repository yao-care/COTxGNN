---
layout: default
title: Atosiban
parent: Solo Predicción del Modelo (L5)
nav_order: 75
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Atosiban: nueva indicación predicha, Glaucoma hereditario primario (nivel de evidencia L5). Indicación original: Atosiban"
monitor_inn: "ATOSIBAN"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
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

## Atosiban: De Indicación Registrada (Atosiban) a Glaucoma Hereditario Primario
{: .text-alpha }

## Resumen en Una Frase

Atosiban es un antagonista de los receptores de oxitocina y vasopresina V1A, usado como tocolítico para retrasar el parto prematuro; en Colombia sus registros solo declaran "atosiban" como indicación.
El modelo TxGNN predice que podría ser efectivo para **glaucoma hereditario primario**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es solo una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Atosiban (el registro sanitario no detalla una indicación clínica; el uso conocido es tocolítico en amenaza de parto prematuro) |
| Nueva Indicación Predicha | Glaucoma hereditario primario |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Atosiban es (traducción no oficial): «Antagonista del receptor de oxitocina». Texto original en inglés: "Oxytocin receptor antagonist" ([ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301), CC BY-SA 3.0; consultado el 2026-11-19). Según la información farmacológica conocida, atosiban es un péptido que se une a los receptores de oxitocina (OXTR) y a los receptores de vasopresina V1A, V1B y V2. Se aprueba como tocolítico en la Unión Europea y otros países para retrasar el parto en mujeres embarazadas de 24 a 33 semanas con signos de parto prematuro.

No se ha establecido un vínculo mecanístico entre el antagonismo de los receptores de oxitocina/vasopresina y la dinámica del humor acuoso o la función de la malla trabecular. Cualquier papel en la regulación de la presión intraocular es hipotético. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, experimental o clínica.

La relación entre la indicación original (uso obstétrico) y el glaucoma es, por tanto, débil y especulativa. Esta predicción debe considerarse solo una hipótesis para generar preguntas de investigación.

### Otras predicciones del modelo

Las siguientes predicciones también carecen de ensayos y literatura, salvo la indicada:

| Posición | Enfermedad | Puntaje TxGNN | Nivel de Evidencia |
|------|------|------|------|
| 2 | Glaucoma de ángulo abierto | 0.9992 | L5 |
| 3 | Milia con hipotricosis congénita | 0.9989 | L5 |
| 4 | Alopecia | 0.9989 | L5 |
| 5 | Hipotricosis simple del cuero cabelludo | 0.9989 | L5 |
| 6 | Enfermedad vascular | 0.9987 | L5 |
| 7 | Alopecia areata difusa | 0.9986 | L5 |
| 8 | Síndrome del desfiladero torácico arterial | 0.9986 | L5 |
| 9 | Síndrome del desfiladero torácico venoso | 0.9986 | L5 |
| 10 | Calcifilaxis visceral | 0.9984 | L5 |

La única predicción con literatura asociada es **enfermedad vascular** (15 publicaciones, casi todas preclínicas sobre oxitocina en cardioprotección en corazón de rata). Esa evidencia es indirecta y la dirección del efecto de un antagonista podría ser desfavorable, dado que la oxitocina parece protectora en esos modelos.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para glaucoma hereditario primario.

<!-- review:begin co-lic-20261105-atosiban-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a Ever Valinject GmbH y están cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-atosiban-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19982404 | TRACTOCILE 37.5 MG/ 5 ML CONCENTRADO PARA SOLUCION POR INFUSION | SOLUCION INYECTABLE | ATOSIBAN | Vigente |
| 19982405 | TRACTOCILE 6.75 MG/0.9 ML SOLUCION PARA INFUSION INTRAVENOSA | SOLUCION INYECTABLE | ATOSIBAN | Vigente |
| 20131612 | EVERPREM® CONCENTRADO PARA SOLUCIÓN PARA INFUSIÓN 37.5 MG/5ML | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | ATOSIBAN | Vigente |
| 20131614 | EVERPREM® SOLUCIÓN PARA INFUSIÓN 6.75 MG/0.9 ML | SOLUCIÓN PARA INFUSIÓN | ATOSIBAN | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-atosiban-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Atosiban los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Forma farmacéutica | SOLUCIÓN PARA INFUSIÓN | 1 |
| Titular del registro | FERRING GMBH | 2 |
| Titular del registro | EVER VALINJECT GMBH. | 1 |
| Titular del registro | EVER VALINJECT GMBH | 1 |
| Descripción ATC | ATOSIBAN | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-atosiban-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología de blancos:** la consulta se completó y devolvió 4 entradas, que corresponden a los blancos farmacológicos de atosiban (receptores V1A, V1B, V2 y de oxitocina), no a interacciones con otros medicamentos.
- **Señal de seguridad indirecta (en la predicción de enfermedad vascular):** una cohorte neonatal (PMID 30646165, 2018) examinó la exposición a tocolíticos y la hemorragia intraventricular y muerte en prematuros. Es una señal de seguridad que requiere interpretación cuidadosa, no evidencia de eficacia.

No se dispone de advertencias ni contraindicaciones del prospecto. Consultar el prospecto para información de seguridad adicional.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para glaucoma hereditario primario se basa únicamente en el modelo (L5), sin ensayos clínicos, literatura ni vínculo mecanístico demostrado. Además, no se dispone de información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-atosiban-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los dos registros sanitarios en Colombia están cancelados y no se dispone de información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-atosiban-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), lo cual es un requisito previo para cualquier evaluación de seguridad
- Complementar los datos del mecanismo de acción desde DrugBank
- Revisión de literatura dirigida sobre receptores de oxitocina/vasopresina y presión intraocular o biología de la malla trabecular
- Evaluar la compatibilidad de la vía de administración: atosiban es un péptido de uso intravenoso, y una indicación oftalmológica probablemente requeriría una formulación y vía distintas
- Valorar si la predicción de enfermedad vascular merece una revisión como pregunta de investigación, considerando que la evidencia disponible sugiere un posible efecto desfavorable de un antagonista

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a Ever Valinject GmbH y están cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "los dos registros sanitarios en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

