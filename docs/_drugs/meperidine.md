---
layout: default
title: Meperidine
parent: Solo Predicción del Modelo (L5)
nav_order: 427
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Meperidine: nueva indicación predicha, Síndrome de Tourette (nivel de evidencia L5). Indicación original: Petidina"
monitor_inn: "meperidine"
predicted_indications: ["Tourette syndrome", "trichotillomania"]
---

# Meperidine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Meperidina: De Petidina (analgésico opioide) a Síndrome de Tourette
{: .text-alpha }

## Resumen en Una Frase

La meperidina (petidina) es un analgésico opioide. El modelo TxGNN predice que podría ser efectivo para el **síndrome de Tourette**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

<!-- review:begin co-lic-20261105-meperidine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La meperidina (petidina) es un analgésico opioide cuyo único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-meperidine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Petidina (según el registro INVIMA; no se detalla una indicación clínica) |
| Nueva Indicación Predicha | Síndrome de Tourette |
| Puntaje de Predicción TxGNN | 0.9946 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Meperidine (traducción no oficial): «El clorhidrato de meperidina es un agonista opioide con múltiples acciones cualitativamente similares a las de la morfina; las más destacadas de ellas afectan al sistema nervioso central y a los órganos compuestos de músculo liso. Las principales acciones de valor terapéutico son la analgesia y la sedación.» Texto original en inglés: "Meperidine hydrochloride is an opioid agonist with multiple actions qualitatively similar to those of morphine; the most prominent of these involve the central nervous system and organs composed of smooth muscle. The principal actions of therapeutic value are analgesia and sedation." ([DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975), versión del 2026-07-20; consultado el 2026-11-19). Según la información conocida, la meperidina es un agonista sintético del receptor opioide mu, con cierta inhibición de la recaptación de serotonina y una actividad anticolinérgica débil.

Sin embargo, los datos disponibles **no respaldan un vínculo mecanístico** con la supresión de tics. El síndrome de Tourette se asocia a una disregulación de los circuitos cortico-estriato-tálamo-corticales y a hiperactividad dopaminérgica, y no se ha establecido una justificación para usar un agonista opioide en este contexto.

El puntaje alto de TxGNN (0.9946) es una predicción computacional que no está sustentada por evidencia clínica ni bibliográfica. Debe interpretarse como una hipótesis para generar investigación, no como una indicación de eficacia.

**Otra predicción del modelo:** la tricotilomanía (puntaje 0.9939, nivel L5, Hold). Aquí el vínculo es incluso contraintuitivo, porque para esa condición se han explorado antagonistas opioides (como la naltrexona) y no agonistas.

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
| 20008613 | MEPERIDINA CLORHIDRATO 100 MG/2 ML | SOLUCION INYECTABLE | PETIDINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

El titular es el Fondo Nacional de Estupefacientes (Ministerio de Salud y Protección Social).

<!-- review:begin co-lic-20261105-meperidine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El titular es el Fondo Nacional de Estupefacientes (Ministerio de Salud y Protección Social). No hay registros vigentes, lo que limita la disponibilidad práctica del fármaco." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-meperidine-2 -->

---

<!-- review:begin co-lf-20261225-meperidine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Meperidine los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | FONDO NACIONAL DE ESTUPEFACIENTES- MINISTERIO DE SALUD Y PROTECCION SOCIAL | 1 |
| Descripción ATC | PETIDINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-meperidine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no provienen del prospecto):** insuficiencia y enfermedad hepática, epilepsia, enfermedad pulmonar obstructiva crónica, insuficiencia respiratoria, apnea del sueño, hipotiroidismo/mixedema, enfermedad de Addison, glaucoma de ángulo cerrado, hiperplasia prostática benigna, úlcera péptica, enfermedad de la vesícula biliar, hipotensión, anemia falciforme, tromboflebitis, hiperbilirrubinemia (incluido el síndrome de Gilbert), abuso/dependencia de sustancias, y trastornos de los ganglios basales (distonía focal de la mano, blefaroespasmo).
- **Interacciones farmacológicas:** se registran 181 interacciones. Entre las de nivel **mayor** destacan alvimopán, bupropión, morfina, lorcaserina, dolasetrón y palonosetrón. Entre las de nivel moderado se incluyen hiosciamina, loperamida, atropina, glicopirronio, cimetidina, naloxona, fentermina y dronabinol, entre otras.
- **Riesgos adicionales señalados en el análisis:** síndrome serotoninérgico (con IMAO y otros agentes serotoninérgicos), el metabolito neurotóxico normeperidina (riesgo de convulsiones) y potencial de dependencia a opioides.

Consultar el prospecto para la información completa de advertencias y contraindicaciones, ya que no se dispone del texto del prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, sin vínculo mecanístico plausible, con un perfil de seguridad desfavorable (dependencia, normeperidina, interacciones numerosas).

<!-- review:begin co-lic-20261105-meperidine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, sin vínculo mecanístico plausible, con un perfil de seguridad desfavorable (dependencia, normeperidina, interacciones numerosas) y sin registro sanitario vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-meperidine-3 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y un análisis que justifique un vínculo con el síndrome de Tourette.
- Revisión sistemática de la literatura y de registros de ensayos clínicos para esta indicación.
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad.

<!-- review:begin co-lic-20261105-meperidine-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad. / Evaluar alternativas con mejor perfil de seguridad y disponibilidad, dado el estado cancelado del registro." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-meperidine-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyo único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "No hay registros vigentes, lo que limita la disponibilidad práctica del fármaco" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y sin registro sanitario vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Evaluar alternativas con mejor perfil de seguridad y disponibilidad, dado el estado cancelado del registro" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

