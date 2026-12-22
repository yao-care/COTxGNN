---
layout: default
title: Fluconazol
parent: Solo Predicción del Modelo (L5)
nav_order: 376
evidence_level: L5
indication_count: 1
drugbank_id: DB00196
monitor_inn: "Fluconazole"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-22
description: "Fluconazol: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). Indicación original: FLUCONAZOL"
---

# Fluconazol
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

## Fluconazol: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Fluconazol es un antifúngico de la clase de los triazoles, comercializado en Colombia en cápsulas, solución inyectable y suspensión oral.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FLUCONAZOL; SECNIDAZOL; SECNIDAZOL. COMBINACIONES |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9924 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluconazol (traducción no oficial): «El fluconazol es un inhibidor altamente selectivo de la enzima fúngica dependiente del citocromo P450 lanosterol 14-α-desmetilasa. Esta enzima tiene la función de convertir el lanosterol en ergosterol. La consiguiente pérdida de esteroles normales se correlaciona con la acumulación de 14-α-metilesteroles en los hongos y puede ser responsable de la actividad fungistática del fluconazol.» Texto original en inglés: "Fluconazole is a highly selective inhibitor of fungal cytochrome P450 dependent enzyme lanosterol 14-α-demethylase. This enzyme functions to convert lanosterol to ergosterol. The subsequent loss of normal sterols correlates with the accumulation of 14-α-methyl sterols in fungi and may be responsible for the fungistatic activity of fluconazole." ([DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204), versión del 2026-04-02; consultado el 2026-12-21). Según el conocimiento farmacológico general, fluconazol es un antifúngico triazólico que inhibe la enzima fúngica CYP51 (lanosterol 14-alfa-desmetilasa), con lo que reduce la síntesis de ergosterol, un componente esencial de la membrana de las células fúngicas.

La queratoconjuntivitis epitelial punteada es un patrón clínico con múltiples causas: infección viral, ojo seco, lesión tóxica o por exposición, enfermedad inmunomediada e infección por microsporidios. Fluconazol no tiene actividad esperada frente a las causas virales ni a las no infecciosas. Un fundamento mecanístico solo es concebible para un subgrupo de origen fúngico o, posiblemente, microsporidial, y los datos compilados no aportan evidencia de ninguno de los dos.

Por tanto, el vínculo mecanístico es débil y depende de la etiología. El puntaje de 0,9924 es el resultado de un modelo de predicción y no constituye evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

La lista de registros sanitarios puede ser parcial: se identificaron al menos 20 registros, de los cuales 18 están vigentes y 2 cancelados. Principales registros de fluconazol de un solo componente:

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980782 | FLUCONAZOL CAPSULAS X 150 MG. | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19901231 | FLUCONAZOL 150 MG CÁPSULAS | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19928895 | FARZUL 150 MG CÁPSULAS DURAS | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19930849 | FLUCONAZOL CAPSULAS 200 MG | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19956005 | FLUCONAZOL 200 MG/100ML | SOLUCION INYECTABLE | FLUCONAZOL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo TxGNN, sin ensayos clínicos ni literatura que estudien esta enfermedad, y el vínculo mecanístico es débil y dependiente de la causa. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto aprobado por INVIMA (advertencias y contraindicaciones), pues es un vacío bloqueante para el tamizaje de seguridad
- Datos detallados del mecanismo de acción
- Revisión de literatura sobre fluconazol en queratitis o queratoconjuntivitis fúngica o por microsporidios
- Definir la etiología específica (fúngica o microsporidial) en la que podría ser aplicable
- Evaluar la compatibilidad de las vías de administración (oral, intravenosa y tópica ocular) con la indicación propuesta

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

