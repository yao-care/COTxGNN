---
layout: default
title: Lidocaina
parent: Solo Predicción del Modelo (L5)
nav_order: 516
evidence_level: L5
indication_count: 10
drugbank_id: DB00281
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-12-22
description: "Lidocaina: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). Indicación original: LIDOCAINA COMBINACIONES"
---

# Lidocaina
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

## Lidocaina: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

La lidocaína es un anestésico local que bloquea los canales de sodio dependientes de voltaje y se comercializa en Colombia en varias formas farmacéuticas.
El modelo TxGNN predice que podría ser efectiva para **Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero para esta predicción **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe, por lo que se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LIDOCAINA COMBINACIONES; TIAMINA (VIT B1); LIDOCAINA; DEXAMETASONA; NEOMICINA; CIANOCOBALAMINA COMBINACIONES |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lidocaina (traducción no oficial): «La lidocaína estabiliza la membrana neuronal al inhibir los flujos iónicos necesarios para el inicio y la conducción de los impulsos, con lo que produce una acción anestésica local.» Texto original en inglés: "Lidocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: lidocaine hydrochloride prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a36a6de-40d5-41ba-bb5f-39d36c267b7f), versión del 2026-09-24; consultado el 2026-12-21). Por su clase farmacológica, la lidocaína bloquea los canales de sodio dependientes de voltaje y, en teoría, podría reducir el dolor de la superficie ocular.

Ese efecto es sintomático. La queratoconjuntivitis epitelial punteada es una alteración de la superficie ocular y la lidocaína no actúa sobre su causa. Además, los anestésicos tópicos pueden ser tóxicos para el epitelio corneal, así que el uso prolongado sería una preocupación en esta condición.

El puntaje alto del modelo es solo una predicción. No hay estudios clínicos ni bibliográficos que confirmen un beneficio terapéutico, y la relación con la indicación original aún no ha sido evaluada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19927232 | NEWCAINA® 2% E80 | SOLUCION INYECTABLE | LIDOCAINA COMBINACIONES | Vigente |
| 19929371 | LIDOCAINA 2% E-100 | SOLUCION INYECTABLE | LIDOCAINA COMBINACIONES | Vigente |
| 19935632 | B-VIT HT | SOLUCION INYECTABLE | TIAMINA (VIT B1) | Vigente |
| 19980849 | LIDOCAINA HCL 2% JALEA ESTERIL | JALEA | LIDOCAINA | Vigente |
| 19982562 | VERSATIS® 5% PARCHES | TRANSDERMICOS | LIDOCAINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

La lidocaína tiene estado de mercado **Comercializado** en Colombia. Hay registros sanitarios vigentes, y la lista de registros recopilada puede ser parcial. Las formas farmacéuticas registradas incluyen solución inyectable, jalea, parches transdérmicos, crema, gel, ungüento tópico, solución bucal, tableta bucal y solución ótica. En los datos compilados no figura ninguna presentación oftálmica específica.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni publicaciones que estudien directamente esta enfermedad (nivel L5). El mecanismo solo permite esperar un alivio sintomático, y el riesgo de toxicidad corneal con anestésicos tópicos hace inadecuado avanzar sin más evidencia.

**Para avanzar se necesita:**
- Revisión sistemática de literatura y de registros de ensayos específicos para queratoconjuntivitis epitelial punteada.
- Datos de mecanismo de acción (por ejemplo, desde DrugBank) y análisis de la relación mecanística con la enfermedad.
- Información de advertencias y contraindicaciones del prospecto de INVIMA, en especial sobre toxicidad corneal.
- Evaluación de compatibilidad de la vía de administración (oftálmica) con las presentaciones disponibles en Colombia.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: lidocaine hydrochloride prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a36a6de-40d5-41ba-bb5f-39d36c267b7f) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

