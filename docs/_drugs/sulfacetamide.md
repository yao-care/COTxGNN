---
layout: default
title: Sulfacetamide
parent: Solo Predicción del Modelo (L5)
nav_order: 594
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sulfacetamide: nueva indicación predicha, Vasculitis postinfecciosa (nivel de evidencia L5). Indicación original: Sulfacetamida"
monitor_inn: "sulfacetamide"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "otitis externa", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "punctate epithelial keratoconjunctivitis", "exposure keratitis", "parasitic eyelid infestation"]
---

# Sulfacetamide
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

## Sulfacetamida: De Indicación Original (Sulfacetamida oftálmica) a Vasculitis Postinfecciosa
{: .text-alpha }

## Resumen en Una Frase

Sulfacetamida es una sulfonamida antibacteriana de uso tópico; en los datos del INVIMA figura como solución oftálmica al 10% (SULFAOFTAL®).
El modelo TxGNN predice que podría ser efectiva para **vasculitis postinfecciosa**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata únicamente de una predicción computacional.

<!-- review:begin co-lic-20261201s-sulfacetamide-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Sulfacetamida es una sulfonamida antibacteriana de uso tópico, comercializada en Colombia como solución oftálmica al 10% (SULFAOFTAL®)." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-sulfacetamide-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Sulfacetamida (solución oftálmica; el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Vasculitis postinfecciosa |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sulfacetamide (traducción no oficial): «El mecanismo de acción de las sulfonamidas más ampliamente aceptado es la teoría de Woods-Fildes, basada en que las sulfonamidas actúan como inhibidores competitivos de la utilización del ácido para-aminobenzoico (PABA), un componente esencial para el crecimiento bacteriano.» Texto original en inglés: "The most widely accepted mechanism of action of sulfonamides is the Woods-Fildes theory, based on sulfonamides acting as a competitive inhibitor of para-aminobenzoic acid (PABA) utilization, an essential component for bacterial growth." ([DailyMed: Klaron (sulfacetamide sodium) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66ab38ea-5cea-47be-97f2-486517999fb0), versión del 2020-08-31; consultado el 2026-11-19). Según la información conocida, la sulfacetamida es una sulfonamida tópica que inhibe la dihidropteroato sintasa bacteriana, bloqueando la síntesis de ácido fólico en las bacterias, y su uso establecido es en infecciones oculares bacterianas, como la conjuntivitis.

La vasculitis postinfecciosa es un proceso mediado por el sistema inmune que aparece después de una infección. Un antibacteriano actúa sobre la bacteria activa, no sobre la respuesta inmunitaria secuelar. Por ello, **no se ha establecido un vínculo mecanístico plausible**: el puntaje alto de TxGNN (0.9999) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una razón farmacológica sólida.

Otras predicciones del modelo tampoco cuentan con respaldo clínico. Las más plausibles biológicamente son **otitis externa** y **queratoconjuntivitis epitelial punctata**, por la naturaleza antibacteriana y oftálmica del fármaco, aunque ambas carecen de ensayos y literatura. Para otitis externa existen además tratamientos tópicos establecidos (gotas de fluoroquinolonas o aminoglucósidos).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la indicación principal (vasculitis postinfecciosa) actualmente no hay literatura relacionada disponible.

En predicciones secundarias se identificaron dos publicaciones, ninguna de las cuales demuestra eficacia:

<!-- review:begin co-lic-20261105-sulfacetamide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario existente (Laboratorios Blaskov SAS) está cancelado, por lo que actualmente no hay producto vigente en el mercado colombiano." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfacetamide-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3157322](https://pubmed.ncbi.nlm.nih.gov/3157322/) | 1985 | Reporte de caso | American Journal of Ophthalmology | Niño de 8 años con eritema multiforme mayor tras uso tópico de sulfacetamida sódica por conjuntivitis. Es una señal de seguridad, no de eficacia (predicción: queratitis por exposición). |
| [18561612](https://pubmed.ncbi.nlm.nih.gov/18561612/) | 2007 | Observacional/Revisión | Annales Academiae Medicae Stetinensis | Describe el papel de *Demodex* en la blefaritis marginal crónica; trata la etiología de la enfermedad y no evalúa la sulfacetamida (predicción: infestación parasitaria del párpado). |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20022399 | SULFAOFTAL ® 10% SOLUCION OFTÁLMICA | SOLUCION OFTALMICA | SULFACETAMIDA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-sulfacetamide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sulfacetamide los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OFTALMICA | 1 |
| Titular del registro | LABORATORIOS BLASKOV SAS | 1 |
| Descripción ATC | SULFACETAMIDA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sulfacetamide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN/PrimeKG, no texto de prospecto): hipertensión, porfiria (hereditaria y del metabolismo de porfirinas), enfermedad renal, enfermedad hematológica, enfermedad hepática, enfermedad de la vesícula biliar, exantema, queratitis por herpes simple, glaucoma de ángulo abierto y de ángulo cerrado, hipertensión ocular, diabetes mellitus y cetoacidosis diabética, hiperplasia prostática benigna, enfermedad cardíaca y cardiovascular, enfermedad coronaria, paro cardíaco súbito, trastornos de la conducción cardíaca, deficiencia de G6PD, enfermedad por depósito de glucógeno, cistinuria, galactosemia, dermatitis e hipertiroidismo. Deben verificarse contra el prospecto oficial.
- **Señal de seguridad en la literatura**: reporte de eritema multiforme mayor tras sulfacetamida tópica (1985), reacción cutánea grave propia de las sulfonamidas.
- **Síndrome urémico hemolítico asociado a infección**: las predicciones del modelo para esta condición conllevan preocupaciones de seguridad más que beneficio potencial, pues los antibióticos generalmente no se recomiendan en el SUH por STEC.
- No se encontraron interacciones farmacológicas en la consulta realizada.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo (nivel L5), sin ensayos ni literatura, y carece de plausibilidad mecanística, ya que un antibacteriano tópico no actúa sobre una vasculitis inmunomediada.

<!-- review:begin co-lic-20261105-sulfacetamide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el puntaje del modelo (nivel L5), sin ensayos ni literatura, y carece de plausibilidad mecanística, ya que un antibacteriano tópico no actúa sobre una vasculitis inmunomediada. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfacetamide-2 -->

**Para avanzar se necesita:**
- Obtener el prospecto del INVIMA (advertencias y contraindicaciones), que constituye una brecha bloqueante para la evaluación de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Si se desea continuar, priorizar indicaciones con mayor plausibilidad biológica (otitis externa, queratoconjuntivitis infecciosa) frente a vasculitis postinfecciosa, con revisión sistemática de la literatura y comparación con tratamientos estándar.
- Evaluar la viabilidad regulatoria.

<!-- review:begin co-lic-20261105-sulfacetamide-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la viabilidad regulatoria, dado que no existe registro vigente." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfacetamide-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario existente (Laboratorios Blaskov SAS) está cancelado, por lo que actualmente no hay producto vigente en el mercad" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no existe registro vigente" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Klaron (sulfacetamide sodium) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66ab38ea-5cea-47be-97f2-486517999fb0) |
| 2026-12-01 | „comercializada como solución oftálmica al 10%“ → figura en los datos del INVIMA | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

