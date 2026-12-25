---
layout: default
title: Trimethoprim
parent: Solo Predicción del Modelo (L5)
nav_order: 646
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Trimethoprim: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (nivel de evidencia L5). Indicación original: Sulfametoxazol y trimetoprim (combinación antibacteriana)"
monitor_inn: "Trimethoprim"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
---

# Trimethoprim
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Trimetoprima: De Sulfametoxazol y Trimetoprim a Queratoconjuntivitis Epitelial Punteada
{: .text-alpha }

## Resumen en Una Frase

Trimetoprima es un antibacteriano que en Colombia figura sobre todo en la combinación sulfametoxazol y trimetoprim, en tabletas, suspensión oral y solución inyectable; también hay un ungüento oftálmico.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta indicación específica. Es una predicción puramente computacional.

<!-- review:begin co-lic-20261201f-trimethoprim-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Trimetoprima es un antibacteriano que en Colombia se registró como parte de la combinación sulfametoxazol y trimetoprim, en tabletas de uso oral." Se corrigió la descripción de las formas farmacéuticas (revisión 2026-12-01): la frase se basaba solo en parte de los registros; se contrastó con todos los registros sanitarios de este principio activo en los datos del INVIMA (Código Único de Medicamentos, datos de 2026-03 y estado vigente). Las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201f-trimethoprim-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Sulfametoxazol y trimetoprim (combinación antibacteriana) |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trimethoprim (traducción no oficial): «La trimetoprima bloquea la producción de ácido tetrahidrofólico a partir de ácido dihidrofólico al unirse a la enzima necesaria, la dihidrofolato reductasa, e inhibirla de forma reversible. Esta unión es mucho más fuerte para la enzima bacteriana que para la enzima correspondiente de los mamíferos.» Texto original en inglés: "Trimethoprim blocks the production of tetrahydrofolic acid from dihydrofolic acid by binding to and reversibly inhibiting the required enzyme, dihydrofolate reductase. This binding is very much stronger for the bacterial enzyme than for the corresponding mammalian enzyme." ([DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597), versión del 2026-11-15; consultado el 2026-11-19). Según el conocimiento general, la trimetoprima inhibe la enzima bacteriana dihidrofolato reductasa y bloquea la síntesis de folato, por lo que tiene actividad contra bacterias comunes de la superficie ocular. Su eficacia como antibacteriano está bien establecida, sobre todo en combinación con sulfametoxazol.

La relación con la nueva indicación es débil. La trimetoprima oftálmica, normalmente combinada con polimixina B, ya se usa en infecciones bacterianas de la superficie ocular. Sin embargo, la queratoconjuntivitis epitelial punteada suele ser de origen viral (por ejemplo, adenoviral) o inflamatorio. Un mecanismo antibacteriano no tiene un vínculo directo claro con esa causa, salvo que exista un componente bacteriano.

El puntaje del modelo TxGNN (deep learning) es muy alto (0.9957), pero puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No hay estudios que lo confirmen, así que debe tratarse como una hipótesis inicial.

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
| 19904212 | TRIMETOPRIM SULFA TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19939728 | SUPRIBAC®F SUSPENSIÓN | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19940672 | SUPRIBAC SIMPLE SUSPENSION | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951050 | TRIMETROPRIMA160 MGSULFAMETOXAZOL 800 MG TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951051 | DECASULF FORTE TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261105-trimethoprim-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "No hay registros vigentes. Además, la única forma farmacéutica registrada es oral, y no existe una presentación oftálmica en el mercado colombiano según los datos disponibles." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. También se eliminó la frase según la cual la única forma farmacéutica registrada es oral y no existe presentación oftálmica: según los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) figuran también soluciones inyectables (por ejemplo 19995087) y un ungüento oftálmico (OQ-PLUS®, 19987851). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trimethoprim-1 -->

---

<!-- review:begin co-lf-20261225-trimethoprim-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trimethoprim los datos contienen 20 registro(s): 20 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION ORAL | 8 |
| Forma farmacéutica | TABLETA | 7 |
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Forma farmacéutica | UNGUENTO OFTALMICO | 1 |
| Titular del registro | LABORATORIOS ECAR S.A. | 3 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 2 |
| Titular del registro | COLOMBIANA DE SUMINISTROS MEDICOS HOSPITALARIOS LTDA - COLMED LTDA | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICAS.A. | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Titular del registro | PENTACOOP S.A. | 1 |
| Titular del registro | otros 11 valor(es) | 11 |
| Descripción ATC | SULFAMETOXAZOL Y TRIMETOPRIM | 19 |
| Descripción ATC | ANTIBIOTICOS DIFERENTES COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 20 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trimethoprim-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo asociadas al fármaco** (según relaciones fármaco-enfermedad del grafo de conocimiento, no según el prospecto):
  - Porfiria (incluida la hereditaria) y trastornos del metabolismo de las porfirinas
  - Enfermedad renal y enfermedad hepática
  - Enfermedad de la vesícula biliar
  - Trombocitopenia, neutropenia y agranulocitosis
  - Deficiencia de G6PD
  - Anemia por deficiencia de ácido fólico
  - Colitis por *Clostridium difficile* y enterocolitis necrosante perinatal
  - Enfermedad por almacenamiento de glucógeno, cistinuria, galactosemia y piuria por uréter (pioureter)
- **Interacciones farmacológicas**: se identificaron 100 interacciones. En las 20 principales disponibles:
  - **Mayores**: citrato de potasio, bicarbonato de potasio, cloruro de potasio y gluconato de potasio. Todas implican riesgo de hiperpotasemia.
  - **Moderadas**: metformina, pioglitazona, rosiglitazona, repaglinida, balsalazida, ácido picosulfúrico y sapropterina.
  - **Nivel no determinado**: pantoprazol, doxiciclina, clotrimazol, morfina, omeprazol, sucralfato, vancomicina, lactulosa y simvastatina.

Estas interacciones corresponden al uso sistémico. Para una formulación oftálmica tópica la exposición sistémica sería mucho menor, pero esto debería confirmarse.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene respaldo de ensayos clínicos ni de literatura (nivel L5), y el vínculo mecanístico con una enfermedad frecuentemente viral es débil.

<!-- review:begin co-lic-20261105-trimethoprim-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción no tiene respaldo de ensayos clínicos ni de literatura (nivel L5), y el vínculo mecanístico con una enfermedad frecuentemente viral es débil. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trimethoprim-2 -->

**Para avanzar se necesita:**
- Revisar la literatura sobre la etiología de la queratoconjuntivitis epitelial punteada y determinar si existe un subtipo bacteriano tratable con trimetoprima.
- Obtener datos del mecanismo de acción y las advertencias y contraindicaciones del prospecto (INVIMA), que no están disponibles actualmente.
- Evaluar la viabilidad de una formulación oftálmica y su vía de administración.

<!-- review:begin co-lic-20261125-trimethoprim-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Evaluar la viabilidad de una formulación oftálmica y su vía de administración, ya que en Colombia solo se registró la forma oral." Eliminado: en Colombia hay también registros inyectables y un ungüento oftálmico con trimetoprima; se quitó la premisa. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-trimethoprim-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "No hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597) |
| 2026-11-25 | «administración, ya que en Colombia solo se registró la forma oral» → «administración» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | formas: no solo tabletas orales | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 20 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

