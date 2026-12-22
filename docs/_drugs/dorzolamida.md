---
layout: default
title: Dorzolamida
parent: Solo Predicción del Modelo (L5)
nav_order: 299
evidence_level: L5
indication_count: 7
drugbank_id: DB00869
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-12-22
description: "Dorzolamida: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) (nivel de evidencia L5). Indicación original: TIMOLOL COMBINACIONES"
---

# Dorzolamida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Dorzolamida: Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Resumen en Una Frase

Dorzolamida es un inhibidor tópico de la anhidrasa carbónica II, utilizado en solución oftálmica para reducir la presión intraocular.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TIMOLOL COMBINACIONES; DORZOLAMIDA |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 14) |
| Número de Registros Sanitarios | 14 (vigentes: 12) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dorzolamida (traducción no oficial): «La anhidrasa carbónica (AC) es una enzima presente en muchos tejidos del organismo, incluido el ojo. Cataliza la reacción reversible que comprende la hidratación del dióxido de carbono y la deshidratación del ácido carbónico. […] La solución oftálmica de clorhidrato de dorzolamida contiene clorhidrato de dorzolamida, un inhibidor de la anhidrasa carbónica II humana.» Texto original en inglés: "Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II." ([DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea), versión del 2026-11-14; consultado el 2026-12-21). Por conocimiento general, la dorzolamida inhibe la anhidrasa carbónica II en el cuerpo ciliar del ojo y disminuye la secreción de humor acuoso, lo que reduce la presión intraocular.

La hipotricosis simple hereditaria es un trastorno genético del folículo piloso (asociado a variantes en genes como CDSN, APCDD1 o RPL21) sin relación conocida con la inhibición de la anhidrasa carbónica. No se ha podido establecer un vínculo mecanístico plausible entre ambos.

El puntaje alto (0,9995) es únicamente una salida del modelo. Probablemente refleja similitudes estructurales entre redes de enfermedades y no una justificación biológica. Por ello, esta predicción debe considerarse especulativa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Los datos muestran 14 registros sanitarios, todos de producto de ingrediente único en solución oftálmica: 12 vigentes y 2 sin comercializar. Principales registros:

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19934159 | GLAUCOTENSIL® T | SOLUCION OFTALMICA | TIMOLOL COMBINACIONES | Vigente |
| 19937946 | DORZOPT® | SOLUCION OFTALMICA | TIMOLOL COMBINACIONES | Vigente |
| 19983819 | DORZOLAM® SOLUCION OFTALMICA | SOLUCION OFTALMICA | DORZOLAMIDA | Vigente |
| 19989599 | DORTIM SOLUCIÓN OFTÁLMICA | SOLUCION OFTALMICA | TIMOLOL COMBINACIONES | Vigente |
| 19992655 | DORPRETIM ® SOLUCIÓN OFTALMICA | SOLUCION OFTALMICA | TIMOLOL COMBINACIONES | Vigente |

Se muestran 5 de 14 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal no cuenta con ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre la inhibición de la anhidrasa carbónica y la hipotricosis hereditaria. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y justificación biológica que conecte la anhidrasa carbónica con el ciclo del folículo piloso
- Estudios preclínicos (modelos de folículo piloso) antes de considerar cualquier estudio clínico
- Revisión del prospecto de INVIMA para completar la información de advertencias y contraindicaciones
- Evaluación de la viabilidad de una vía de administración adecuada, ya que los productos disponibles son solo soluciones oftálmicas

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

