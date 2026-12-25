---
layout: default
title: Verapamil
parent: Solo Predicción del Modelo (L5)
nav_order: 657
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
description: "Verapamil: nueva indicación predicha, Bloqueo de rama (término obsoleto) (nivel de evidencia L5). Indicación original: Trandolapril y bloqueadores de canales de calcio"
monitor_inn: "verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
---

# Verapamil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Verapamilo: De Bloqueador de Canales de Calcio (asociado a Trandolapril) a Bloqueo de Rama Haz de His (obsoleto)
{: .text-alpha }

## Resumen en Una Frase

Verapamilo es un bloqueador de canales de calcio, registrado en Colombia como parte de la combinación con trandolapril (TARKA® SR), usado originalmente en el tratamiento cardiovascular.
El modelo TxGNN predice que podría ser efectivo para **bloqueo de rama (término obsoleto)**, con **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.
La predicción se basa únicamente en el puntaje del modelo y, según el análisis mecanístico, no cuenta con respaldo biológico sólido.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Trandolapril y bloqueadores de canales de calcio |
| Nueva Indicación Predicha | Bloqueo de rama (término obsoleto) |
| Puntaje de Predicción TxGNN | 0.9962 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Verapamil (traducción no oficial): «Angina: El mecanismo de acción preciso del clorhidrato de verapamilo como agente antianginoso aún no se ha determinado por completo, pero incluye los dos mecanismos siguientes: 1. Relajación y prevención del espasmo de las arterias coronarias: El clorhidrato de verapamilo dilata las arterias coronarias principales y las arteriolas coronarias, tanto en las regiones normales como en las isquémicas, y es un potente inhibidor del espasmo de las arterias coronarias, ya sea espontáneo o inducido por ergonovina.» Texto original en inglés: "Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c), versión del 2026-10-30; consultado el 2026-11-19). Según la información conocida, el verapamilo es un antiarrítmico de clase IV que bloquea los canales de calcio tipo L y enlentece la conducción del nodo auriculoventricular. En Colombia se registró en combinación con trandolapril (un inhibidor de la ECA) como tratamiento antihipertensivo.

La relación con la nueva indicación es débil. El bloqueo de rama es un defecto de conducción del sistema His-Purkinje que depende en gran medida de los canales de sodio, y enlentecer la conducción podría empeorarlo. Además, la etiqueta de la enfermedad está marcada como "obsoleta", lo que sugiere un artefacto de la ontología más que una indicación clínica real.

Por lo tanto, el alto puntaje de TxGNN no tiene sustento mecanístico claro. Debe leerse como una señal computacional sin validar y no como una hipótesis terapéutica creíble.

### Otras indicaciones predichas (contexto)

| Rango | Indicación Predicha | Puntaje | Nivel | Comentario |
|---|---|---|---|---|
| 2 | Enfermedad renal hipertensiva maligna | 0.9927 | L5 | Plausible como antihipertensivo, pero es una emergencia manejada normalmente con fármacos intravenosos; sin evidencia |
| 3 | Hipertensión renovascular maligna | 0.9927 | L5 | Dos artículos recuperados sin evidencia de eficacia del verapamilo |
| 4 | Hipertensión pulmonar por enfermedad pulmonar o hipoxia | 0.9926 | L4 | Solo estudios preclínicos indirectos; la clase puede empeorar el equilibrio V/Q |
| 5 | Hipertensión pulmonar de mecanismo multifactorial incierto | 0.9926 | L5 | No es un agente recomendado; sin evidencia |
| 6 | Síndrome de Braddock | 0.9915 | L5 | Sin vínculo mecanístico identificado |
| 7 | Parálisis periódica con síndrome compartimental transitorio | 0.9908 | L5 | Vínculo conceptual con canales de calcio, pero efecto no demostrado |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (bloqueo de rama).

<!-- review:begin co-lic-20261105-verapamil-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario está cancelado, por lo que actualmente no hay producto vigente con verapamilo en este registro." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-verapamil-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 230359 | TARKA® SR TABLETAS | TABLETA DE LIBERACION PROLONGADA | TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO | Vigente |
| 36606 | VERAPAMILO 80 MG | TABLETA RECUBIERTA | VERAPAMIL | Vigente |
| 36782 | VERAPAMILO 120MG. | TABLETA CUBIERTA (GRAGEA) | VERAPAMIL | Vigente |
| 37892 | VERAPAMILO CLORHIDRATO TABLETAS RECUBIERTAS 80 MG. | TABLETA RECUBIERTA | VERAPAMIL | Vigente |
| 20009937 | VERAPAMILO CLORHIDRATO5MG/2 ML | SOLUCION INYECTABLE | VERAPAMIL | Temp. no comerc - Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-verapamil-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Verapamil los datos contienen 5 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA (GRAGEA) | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO LAFRANCOL S.A.S. | 1 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Descripción ATC | VERAPAMIL | 3 |
| Descripción ATC | TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-verapamil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (no provienen del prospecto): bloqueo auriculoventricular, insuficiencia cardíaca, estenosis aórtica, cardiomiopatía hipertrófica, taquicardia ventricular, trastornos hipotensivos, miastenia gravis, enfermedad renal, enfermedad hepática, neutropenia/agranulocitosis y angioedema (incluido el inducido por bloqueadores del sistema renina-angiotensina-aldosterona; parte de ellas se relaciona con el componente trandolapril de la combinación).
- **Interacciones farmacológicas**: se identificaron 328 interacciones. Entre las principales:
  - **Mayor**: loperamida.
  - **Moderadas**: cimetidina, claritromicina, aprepitant, bupropión, metformina, canagliflozina, ácido acetilsalicílico, corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida) y sales de calcio (carbonato, cloruro, citrato, acetato, fosfato).
  - **Menor**: morfina.

Consultar el prospecto para la información completa de advertencias, ya que no se obtuvo el texto del prospecto de INVIMA.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal carece de ensayos clínicos y literatura, tiene nivel de evidencia L5 y es mecanísticamente contradictoria (el bloqueo de calcio puede empeorar los defectos de conducción). Además, la enfermedad aparece como término obsoleto.

<!-- review:begin co-lic-20261105-verapamil-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, la enfermedad aparece como término obsoleto y el producto registrado en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-verapamil-2 -->

**Para avanzar se necesita:**
- Aclarar si el término "bloqueo de rama (obsoleto)" corresponde a un artefacto de la ontología y reemplazarlo por un término vigente.
- Obtener el prospecto de INVIMA (advertencias y contraindicaciones) y el mecanismo de acción detallado desde DrugBank.
- Considerar priorizar indicaciones con mayor plausibilidad farmacológica (p. ej., hipertensión renovascular o enfermedad renal hipertensiva) y realizar una revisión sistemática específica de verapamilo.
- Confirmar la situación regulatoria actual del verapamilo en Colombia.

<!-- review:begin co-lic-20261105-verapamil-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria actual del verapamilo en Colombia, dado que el único registro identificado está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-verapamil-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario está cancelado, por lo que actualmente no hay producto vigente con verapamilo en este registro" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el producto registrado en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro identificado está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

