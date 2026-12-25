---
layout: default
title: Loperamide
parent: Solo Predicción del Modelo (L5)
nav_order: 408
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "chronic follicular conjunctivitis", "conjunctival folliculosis", "serous conjunctivitis except viral", "parasitic conjunctivitis", "Angelucci syndrome"]
description: "Loperamide: nueva indicación predicha, Conjuntivitis contagiosa aguda (acute contagious conjunctivitis) (nivel de evidencia L5). Indicación original: LOPERAMIDA"
---

# Loperamide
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

## Loperamide: Conjuntivitis contagiosa aguda (acute contagious conjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Loperamida es un antidiarreico oral (agonista opioide periférico), cuyo registro sanitario en Colombia solo indica "LOPERAMIDA" como indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis contagiosa aguda**, pero hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo, sin plausibilidad mecanística identificada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LOPERAMIDA |
| Nueva Indicación Predicha | Conjuntivitis contagiosa aguda (acute contagious conjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Loperamide (traducción no oficial): «Los estudios in vitro y en animales muestran que las cápsulas de clorhidrato de loperamida actúan al enlentecer la motilidad intestinal y al afectar el movimiento de agua y electrolitos a través del intestino. La loperamida se une al receptor de opiáceos en la pared intestinal.» Texto original en inglés: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b), versión del 2026-07-09; consultado el 2026-11-19). Según la información conocida, loperamida es un agonista de receptores opioides mu de acción periférica que actúa sobre las neuronas del plexo mientérico intestinal y reduce la motilidad gastrointestinal, lo que explica su uso en la diarrea.

**La predicción no resulta razonable desde el punto de vista mecanístico.** No existe un vínculo plausible entre la reducción de la motilidad intestinal y la inflamación infecciosa de la conjuntiva. El puntaje alto de TxGNN (0.9997) es solo una predicción del modelo y probablemente es un artefacto del modelo TxGNN (aprendizaje profundo). Además, varias predicciones del mismo grupo (conjuntivitis, conjuntivitis pseudomembranosa, conjuntivitis folicular crónica, foliculosis conjuntival, conjuntivitis serosa, conjuntivitis parasitaria) comparten puntajes idénticos o casi idénticos, lo que sugiere una propagación por ontología y no una señal independiente.

Entre las otras predicciones evaluadas, **disentería amebiana** (0.9995) y **gastroduodenitis** (0.9977) son más cercanas al campo gastrointestinal, pero la literatura disponible las muestra como señales de **daño**, no de eficacia (véase Consideraciones de Seguridad).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para conjuntivitis contagiosa aguda.

Como referencia, para otras indicaciones predichas existe la siguiente literatura, que sugiere riesgos y no beneficios:

<!-- review:begin co-lic-20261105-loperamide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los 4 registros están cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-loperamide-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Reporte de caso | Journal of Travel Medicine | Colitis amebiana fulminante tras uso intenso de loperamida; el fármaco pudo influir en el curso de la enfermedad (megacolon tóxico). |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Reporte de caso | Cureus | Depresión respiratoria inducida por loperamida en inflamación gastrointestinal grave secundaria a quimioterapia, probablemente por mayor absorción sistémica con la barrera intestinal comprometida. |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Revisión | The American Journal of Medicine | Revisión del tratamiento no líquido y la quimioprofilaxis de la diarrea aguda; los agentes inespecíficos reducen los síntomas de la diarrea. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19924345 | PANGETAN NF TABLETAS | TABLETA | LOPERAMIDA | Vigente |
| 20046526 | LOPERAMIDA CLORHIDRATO2MG | TABLETA | LOPERAMIDA | Vigente |
| 207751 | LOPERAMIDA CLORHIDRATO 2MG TABLETAS | TABLETA | LOPERAMIDA | Vigente |
| 34537 | LOPERAMIDA TABLETAS POR 2 MG. | TABLETA | LOPERAMIDA | Vigente |
| 35895 | LOPERAMIDA CLORHIDRATO 2 MG | TABLETA | LOPERAMIDA | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-loperamide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Loperamide los datos contienen 5 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 5 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | GENFAR S.A. | 1 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 1 |
| Titular del registro | LABORATORIOS ECAR S.A. | 1 |
| Titular del registro | LABORATORIOS MK S.A.S. | 1 |
| Descripción ATC | LOPERAMIDA | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-loperamide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no según el prospecto):** enfermedad hepática, enfermedad de la vesícula biliar, íleo paralítico, obstrucción intestinal, miopatía visceral familiar, disentería, enfermedad diarreica, enfermedad diarreica infecciosa y enfermedad infecciosa intestinal.
- **Señales de seguridad en la literatura:**
  - Colitis amebiana fulminante y megacolon tóxico asociados al uso de loperamida en infecciones invasivas.
  - Depresión respiratoria en inflamación gastrointestinal grave, por posible aumento de la absorción sistémica.
- **Interacciones farmacológicas:** se identificaron 591 interacciones. Entre las de nivel **Mayor**: abiraterona, ranitidina, fosamprenavir y gemfibrozilo. Entre las de nivel **Moderado**: clorfeniramina, dihidrocodeína, codeína, tramadol, acrivastina, salbutamol, etanol, foscarnet, fostamatinib, fostemsavir, galantamina, gemifloxacino, gilteritinib, alfuzosina, feniltoloxamina y cetirizina.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para conjuntivitis contagiosa aguda es solo del modelo (L5), sin ensayos, sin literatura y sin vínculo mecanístico plausible. Todas las predicciones evaluadas quedan en Hold, y las señales disponibles en indicaciones gastrointestinales apuntan a riesgos de seguridad y no a oportunidades de reposicionamiento.

<!-- review:begin co-lic-20261105-loperamide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Todas las predicciones evaluadas quedan en Hold, y las señales disponibles en indicaciones gastrointestinales apuntan a riesgos de seguridad y no a oportunidades de reposicionamiento. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-loperamide-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar DrugBank).
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), requisito previo para cualquier evaluación de seguridad.
- Una hipótesis biológica plausible que vincule la acción opioide periférica con la patología ocular, y estudios preclínicos que la respalden.
- Confirmar si existe alguna vía de administración compatible (la única forma registrada es la tableta oral, no apta para uso ocular).
- Revisar que el puntaje alto proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los 4 registros están cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

