---
layout: default
title: Vasopressin
parent: Solo Predicción del Modelo (L5)
nav_order: 654
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Vasopressin: nueva indicación predicha, Deficiencia congénita de protrombina (nivel de evidencia L5). Indicación original: VASOPRESINA"
monitor_inn: "vasopressin"
predicted_indications: ["congenital prothrombin deficiency", "drug-induced osteoporosis"]
---

# Vasopressin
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

## Vasopresina: De Vasopresina (indicación sin detallar) a Deficiencia Congénita de Protrombina
{: .text-alpha }

## Resumen en Una Frase

La vasopresina cuenta con registros sanitarios en Colombia como solución inyectable, aunque el texto de indicación registrado solo indica el nombre del principio activo ("VASOPRESINA") y no detalla un uso clínico específico.
El modelo TxGNN predice que podría ser efectiva para **deficiencia congénita de protrombina**, pero **no hay ensayos clínicos** y solo **3 publicaciones** indirectas (ninguna sobre protrombina) que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | VASOPRESINA (el registro no detalla una indicación clínica) |
| Nueva Indicación Predicha | Deficiencia congénita de protrombina |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Vasopressin (traducción no oficial): «La vasopresina causa vasoconstricción al unirse a los receptores V 1 del músculo liso vascular acoplados a la vía Gq/11-fosfolipasa C-fosfatidilinositol-trifosfato, lo que produce la liberación de calcio intracelular. Además, la vasopresina estimula la antidiuresis mediante la estimulación de los receptores V 2, que están acoplados a la adenilato ciclasa.» Texto original en inglés: "Vasopressin causes vasoconstriction by binding to V 1 receptors on vascular smooth muscle coupled to the Gq/11-phospholipase C-phosphatidyl-inositol-triphosphate pathway, resulting in the release of intracellular calcium. In addition, vasopressin stimulates antidiuresis via stimulation of V 2 receptors which are coupled to adenyl cyclase." ([DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8), versión del 2026-04-21; consultado el 2026-11-19). Según la información conocida, la vasopresina y su análogo desmopresina (DDAVP) actúan sobre los receptores V2, lo que libera factor von Willebrand y factor VIII desde los depósitos endoteliales.

Este mecanismo es relevante para las deficiencias de factor VIII y de von Willebrand, pero **no tiene un vínculo establecido con la deficiencia de protrombina (factor II)**. El puntaje alto de TxGNN (0.9963) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas dentro del grupo de trastornos de la coagulación, no evidencia biológica de un efecto mecanístico real sobre la protrombina.

La literatura recuperada trata sobre hemofilia A adquirida, deficiencia combinada de factores V/VIII y reemplazo de factor VIII en el embarazo. Es evidencia indirecta, relacionada con DDAVP y no con la vasopresina misma, y ninguna aborda la deficiencia de protrombina.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21115138](https://pubmed.ncbi.nlm.nih.gov/21115138/) | 2011 | Revisión | Autoimmunity Reviews | Hemofilia A adquirida: enfermedad rara (~1 por millón/año) por autoanticuerpos contra el factor VIII, con mortalidad superior al 20%; revisa diagnóstico, etiología y opciones de tratamiento |
| [2607619](https://pubmed.ncbi.nlm.nih.gov/2607619/) | 1989 | Reporte de caso | Rinsho Ketsueki | Administración de DDAVP en un paciente con deficiencia congénita combinada de factores V y VIII |
| [1942544](https://pubmed.ncbi.nlm.nih.gov/1942544/) | 1991 | Reporte de caso | Rinsho Ketsueki | Manejo de cesárea con concentrados de factor VIII en una gestante con deficiencia congénita combinada de factores V y VIII |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20096205 | VASOPRESINA 20 UI /1ML SOLUCIONINYECTABLE | SOLUCION INYECTABLE | VASOPRESINA | Vigente |
| 20272748 | VESAPRESYN® SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | VASOPRESINA | Vigente |
| 20134604 | VASOPRESINA 20 UI/ML | INYECTABLES | VASOPRESINA | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-vasopressin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Vasopressin los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | INYECTABLES | 1 |
| Titular del registro | ADS PHARMA S.A.S. | 1 |
| Titular del registro | VESALIUS PHARMA S.A.S. | 1 |
| Titular del registro | COMERCIAL MEDICA S.A.S. | 1 |
| Descripción ATC | VASOPRESINA | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-vasopressin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 121 interacciones en total. Entre las listadas:
  - **Mayores**: dolasetrón, cisaprida, papaverina, macimorelina.
  - **Moderadas**: famotidina, epinefrina, loperamida, clorpropamida, claritromicina, ácido picosulfúrico, polietilenglicol (3350 con electrolitos), palonosetrón, sulfato de sodio, levofloxacino, ondansetrón, granisetrón, prometazina, cilostazol y heparina.
  - **Menores**: metronidazol.

<!-- review:begin co-lic-20261105-vasopressin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros figuran como cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vasopressin-1 -->

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en la proximidad computacional dentro de la red de conocimiento: no hay ensayos clínicos, la literatura es indirecta y no trata la deficiencia de protrombina, y no existe un vínculo mecanístico establecido.

<!-- review:begin co-lic-20261105-vasopressin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya únicamente en la proximidad computacional dentro de la red de conocimiento: no hay ensayos clínicos, la literatura es indirecta y no trata la deficiencia de protrombina, y no existe un vínculo mecanístico establecido. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vasopressin-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la vasopresina para evaluar un posible vínculo con la protrombina.
- Evidencia preclínica o clínica directa en deficiencia de protrombina.
- Prospecto de INVIMA con advertencias y contraindicaciones para completar el análisis de seguridad (vacío bloqueante).
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-vasopressin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que ambos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vasopressin-3 -->

---

### Nota sobre la segunda predicción

**Osteoporosis inducida por fármacos** (puntaje TxGNN 0.9962, nivel de evidencia L5, decisión Hold): no hay ensayos clínicos ni literatura. La señalización por receptores V1/V2 en células óseas es solo especulativa en entornos preclínicos, y la hiponatremia asociada al exceso de vasopresina se ha vinculado con pérdida ósea, por lo que el efecto podría ser perjudicial y la dirección del efecto es incierta.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros figuran como cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que ambos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

