---
layout: default
title: Amantadine
parent: Solo Predicción del Modelo (L5)
nav_order: 44
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-25
description: "Amantadine: nueva indicación predicha, Encefalitis subaguda de Rasmussen (nivel de evidencia L5). Indicación original: AMANTADINA"
monitor_inn: "amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
---

# Amantadine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Amantadina: De Amantadina (indicación registrada sin detallar) a Rasmussen subacute encephalitis (encefalitis subaguda de Rasmussen)
{: .text-alpha }

## Resumen en Una Frase

La amantadina es un principio activo registrado en Colombia bajo el nombre ZINTERGIA® 100 mg cápsulas; el texto de indicación del registro solo menciona "AMANTADINA", sin detallar el uso aprobado.
El modelo TxGNN predice que podría ser efectiva para **encefalitis subaguda de Rasmussen**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción específica: se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | AMANTADINA (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Encefalitis subaguda de Rasmussen |
| Puntaje de Predicción TxGNN | 0.9948 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amantadine (traducción no oficial): «Se desconoce el mecanismo por el cual la amantadina ejerce su eficacia en el tratamiento de la discinesia en pacientes con enfermedad de Parkinson o como tratamiento complementario de levodopa/carbidopa en pacientes con enfermedad de Parkinson que presentan episodios 'off'. La amantadina es un antagonista no competitivo débil del receptor NMDA.» Texto original en inglés: "The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor." ([DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28), versión del 2026-10-05; consultado el 2026-11-19). Según el conocimiento general, la amantadina es un antagonista del receptor NMDA con acción dopaminérgica, y podría modular la excitotoxicidad mediada por glutamato.

La encefalitis de Rasmussen es un síndrome epiléptico neuroinflamatorio. Una hipótesis plausible es que la modulación glutamatérgica podría ser relevante, pero es **especulativa** y no está confirmada por los datos disponibles. Tampoco se ha establecido la similitud con la indicación original.

Conviene interpretar con cautela el puntaje alto (0.9948): refleja una predicción del modelo, no evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la encefalitis subaguda de Rasmussen.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931778 | ZINTERGIA® 100 MG CAPSULAS | CAPSULA DURA | AMANTADINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-amantadine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Amantadine los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Descripción ATC | AMANTADINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-amantadine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia la amantadina con enfermedades en las que podría estar contraindicada, entre ellas: epilepsia, enfermedad renal, insuficiencia cardíaca congestiva, trastornos psicóticos y otros trastornos mentales (esquizoafectivo, esquizofreniforme), glaucoma de ángulo cerrado, hipotensión ortostática, síndrome de taquicardia postural ortostática, atrofia multisistémica, abuso/dependencia de sustancias, melanoma, dermatitis/eccema atópico y piouréter. Es especialmente relevante la **epilepsia**, dado que la indicación predicha (encefalitis de Rasmussen) cursa con crisis epilépticas.
- **Interacciones farmacológicas**: se identificaron 93 interacciones en total. Entre las principales:
  - **Mayor**: bupropión.
  - **Moderadas**: anticolinérgicos (atropina, escopolamina, hioscina/hiosciamina, glicopirronio, diciclomina, clidinio, mepenzolato, metescopolamina, propantelina, trospio), metoclopramida, polietilenglicol con electrolitos, picosulfato sódico y sulfato de sodio.
  - **Nivel desconocido**: calcitriol, pantoprazol, glimepirida, doxiciclina, metformina.

No se dispone de advertencias ni contraindicaciones del prospecto de INVIMA; se recomienda consultarlo.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y el grafo de conocimiento señala la epilepsia como posible contraindicación.

<!-- review:begin co-lic-20261105-amantadine-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, el único registro sanitario está cancelado y el grafo de conocimiento señala la epilepsia como posible contraindicación." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-amantadine-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA (advertencias y contraindicaciones) y completar los datos del mecanismo de acción en DrugBank.
- Revisión bibliográfica específica sobre amantadina y encefalitis de Rasmussen, así como estudios preclínicos que respalden el vínculo con la modulación glutamatérgica.
- Evaluar el riesgo de la amantadina en pacientes con epilepsia.
- Confirmar la situación regulatoria.

<!-- review:begin co-lic-20261105-amantadine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria, dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-amantadine-2 -->

---

### Nota sobre otras predicciones evaluadas

Las demás predicciones del modelo tienen también puntajes altos pero evidencia limitada:

| Enfermedad predicha | Puntaje TxGNN | Nivel | Recomendación | Observación |
|------|------|------|------|------|
| Deficiencia de transaldolasa | 0.9927 | L5 | Hold | Sin evidencia ni vínculo mecanístico identificable |
| Mielitis | 0.9924 | L4 | Pregunta de investigación | 8 publicaciones, todas sobre síndrome post-polio y fatiga (evidencia indirecta). Incluye un ECA doble ciego de 1995 sobre fatiga (PMID 7611638); las revisiones y guías no respaldan un beneficio claro |
| Neurodegeneración asociada a PLA2G6 | 0.9923 | L4 | Pregunta de investigación | Una sola publicación (PMID 31366412), sobre otra enfermedad (PKAN); evidencia indirecta y solo sintomática |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «La predicción se basa solo en el modelo (nivel L5), sin ensa…» → «La predicción se basa solo en el modelo (nivel L5), sin ensa…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

