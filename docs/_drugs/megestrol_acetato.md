---
layout: default
title: Megestrol Acetato
parent: Solo Predicción del Modelo (L5)
nav_order: 543
evidence_level: L5
indication_count: 7
drugbank_id: DB00351
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
last_modified_at: 2026-12-22
description: "Megestrol Acetato: nueva indicación predicha, Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome) (nivel de evidencia L5). Indicación original: MEGESTROL"
---

# Megestrol Acetato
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

## Megestrol Acetato: Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome)
{: .text-alpha }

## Resumen en Una Frase

Megestrol acetato es un progestágeno sintético que cuenta con un registro sanitario vigente en Colombia.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción específica; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MEGESTROL |
| Nueva Indicación Predicha | Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome) |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Megestrol Acetato (traducción no oficial): «Varios investigadores han informado sobre la propiedad estimulante del apetito del acetato de megestrol y su posible uso en la caquexia. Actualmente se desconoce el mecanismo preciso por el cual el acetato de megestrol produce efectos en la anorexia y la caquexia.» Texto original en inglés: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), versión del 2026-04-14; consultado el 2026-12-21). Según la información conocida, megestrol acetato es un progestágeno sintético que actúa sobre receptores de progesterona, y mecanísticamente podría modular la señalización hormonal en tejido mamario y ovárico.

Sin embargo, este vínculo es especulativo y no está respaldado por ninguna evidencia aportada. Además, un síndrome hereditario es un contexto de predisposición al riesgo y no un estado patológico tratable por sí mismo, por lo que la utilidad clínica de la predicción es limitada.

Cabe señalar que el puntaje alto del modelo no equivale a evidencia clínica. Otras predicciones de la lista, como cáncer de ovario, cuentan con algo más de estudios, pero la predicción principal de este informe es la indicada arriba y no se reemplaza por ellas.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20004640 | MEGETRAL | TABLETA | MEGESTROL | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (progestágeno); no es citotóxico convencional |
| Riesgo de Mielosupresión | Bajo; no se dispone de datos de toxicidad en los datos compilados |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

<!-- review:begin co-lf-20261225-megestrol_acetato-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Megestrol Acetato los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Descripción ATC | MEGESTROL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-megestrol_acetato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura que estudien esta enfermedad, y con un fundamento mecanístico especulativo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Descarga y revisión del prospecto de INVIMA para advertencias y contraindicaciones
- Revisión de literatura específica sobre progestágenos en síndromes hereditarios de cáncer de mama y ovario
- Definir si existe un objetivo clínico tratable en esta población antes de plantear estudios

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

