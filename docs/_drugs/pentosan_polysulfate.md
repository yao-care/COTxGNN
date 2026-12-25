---
layout: default
title: Pentosan Polysulfate
parent: Solo Predicción del Modelo (L5)
nav_order: 508
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Pentosan Polysulfate: nueva indicación predicha, Trastorno primario de liberación plaquetaria (primary release disorde… (nivel de evidencia L5). Indicación original: Pentosano polisulfato de sodio"
monitor_inn: "pentosan polysulfate"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease"]
---

# Pentosan Polysulfate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Pentosano Polisulfato: De Pentosano Polisulfato de Sodio a Trastorno Primario de Liberación Plaquetaria
{: .text-alpha }

## Resumen en Una Frase

El pentosano polisulfato es un polisacárido sulfatado semisintético con actividad anticoagulante tipo heparina; en Colombia su registro sanitario solo indica el nombre del principio activo (pentosano polisulfato de sodio), sin una indicación clínica detallada.
El modelo TxGNN predice que podría ser efectivo para el **trastorno primario de liberación plaquetaria**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.
La predicción se basa únicamente en el modelo y, desde el punto de vista farmacológico, existen razones para dudar de ella.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Pentosano polisulfato de sodio (el registro no detalla una indicación clínica) |
| Nueva Indicación Predicha | Trastorno primario de liberación plaquetaria (primary release disorder of platelets) |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pentosan Polysulfate (traducción no oficial): «Se desconoce el mecanismo de acción del pentosano polisulfato sódico en la cistitis intersticial.» Texto original en inglés: "The mechanism of action of pentosan polysulfate sodium in interstitial cystitis is not known." ([DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593), versión del 2024-09-18; consultado el 2026-11-19). Según la información conocida, el pentosano polisulfato es un polisacárido sulfatado semisintético con actividad anticoagulante similar a la heparina y una débil actividad antitrombótica. Puede interferir con la coagulación y con la función plaquetaria.

En un trastorno de liberación (secreción) plaquetaria, el problema de fondo es que las plaquetas no funcionan adecuadamente y el paciente tiene tendencia al sangrado. Un fármaco que interfiere con la coagulación y la función plaquetaria actúa en sentido contrario a lo que se necesitaría, por lo que no se identificó un vínculo mecanístico terapéutico plausible.

El puntaje alto del modelo probablemente refleja la cercanía en la red de conocimiento con genes y fármacos relacionados con la hemostasia, y no un mecanismo terapéutico real. Además, el fármaco podría empeorar la tendencia al sangrado en estos pacientes.

### Otras predicciones del modelo (todas de nivel L5)

| Enfermedad predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Trombastenia de Glanzmann | 0.9965 | Se debe a la deficiencia o disfunción de la integrina αIIbβ3. No se conoce ningún mecanismo por el que el fármaco restaure esta función, y su efecto anticoagulante agravaría el riesgo de sangrado. |
| Pseudoenfermedad de von Willebrand | 0.9962 | Se debe a variantes con ganancia de función en GP1BA. Una interacción con el factor de von Willebrand o con glicoproteínas plaquetarias es solo teórica y especulativa, y existen preocupaciones de seguridad por sangrado. |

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
| 20177532 | PENTODOL 100 MG CAPSULA | CAPSULA DURA | PENTOSANO POLISULFATO DE SODIO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

El fabricante del registro es Inversiones Plamatech Ltda.

<!-- review:begin co-lic-20261105-pentosan_polysulfate-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El fabricante del registro es Inversiones Plamatech Ltda. No hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pentosan_polysulfate-1 -->

---

<!-- review:begin co-lf-20261225-pentosan_polysulfate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Pentosan Polysulfate los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | INVERSIONES PLAMATECH LTDA | 1 |
| Descripción ATC | PENTOSANO POLISULFATO DE SODIO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-pentosan_polysulfate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad de PrimeKG, no provienen del texto del prospecto): enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, trastornos de la coagulación sanguínea, hemofilia y trombocitopenia inducida por heparina.
- **Interacciones farmacológicas**: se registraron **58 interacciones** (nivel moderado en las mostradas), muchas de ellas con anticoagulantes y antiagregantes plaquetarios, lo que implica mayor riesgo de sangrado. Entre las principales se encuentran:
  - Ácido acetilsalicílico
  - Warfarina
  - Apixabán, edoxabán y betrixabán
  - Clopidogrel
  - Cilostazol y dipiridamol
  - Abciximab y cangrelor
  - Dalteparina
  - Alteplasa y anistreplasa
  - Bivalirudina
  - Defibrótido
  - Caplacizumab
  - Antitrombina III humana
  - Ibritumomab tiuxetán y tositumomab

Las contraindicaciones y advertencias del prospecto del INVIMA no están disponibles; se recomienda consultar el prospecto cuando se obtenga.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (L5), sin ensayos clínicos ni literatura. Además, la actividad anticoagulante del fármaco va en contra de lo que requieren los trastornos plaquetarios y podría aumentar el riesgo de sangrado. Las contraindicaciones del grafo incluyen trastornos de la coagulación y trombocitopenia.

<!-- review:begin co-lic-20261105-pentosan_polysulfate-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Las contraindicaciones del grafo incluyen trastornos de la coagulación y trombocitopenia, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pentosan_polysulfate-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto del INVIMA (advertencias y contraindicaciones), un vacío que bloquea el tamizaje de seguridad.
- Consultar en DrugBank los datos del mecanismo de acción.
- Realizar una revisión de literatura y estudios preclínicos que justifiquen un posible vínculo mecanístico con la función plaquetaria.
- Evaluar la compatibilidad de vía de administración y la similitud con la indicación original (actualmente pendientes).
- Reevaluar la utilidad de continuar con esta línea frente a las otras predicciones (trombastenia de Glanzmann y pseudoenfermedad de von Willebrand), que presentan las mismas limitaciones.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "No hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

