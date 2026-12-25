---
layout: default
title: Evogliptin
parent: Solo Predicción del Modelo (L5)
nav_order: 274
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Evogliptin: nueva indicación predicha, Opsismodisplasia (nivel de evidencia L5). Indicación original: Evogliptina tartrato"
monitor_inn: "evogliptin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy"]
---

# Evogliptin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Evogliptina: De Evogliptina Tartrato (Diabetes Tipo 2) a Opsismodisplasia
{: .text-alpha }

## Resumen en Una Frase

Evogliptina es un inhibidor de la DPP-4 que figura en los datos del INVIMA con el nombre SUGANON®. El registro sanitario indica únicamente "evogliptina tartrato" como indicación; por su clase farmacológica se asocia al tratamiento de la diabetes tipo 2.
El modelo TxGNN predice que podría ser efectivo para **opsismodisplasia**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Se trata solo de una predicción computacional.

<!-- review:begin co-lic-20261201s-evogliptin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Evogliptina es un inhibidor de la DPP-4 comercializado en Colombia con el nombre SUGANON®." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-evogliptin-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Evogliptina tartrato (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Opsismodisplasia |
| Puntaje de Predicción TxGNN | 0.9935 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Evogliptin es (traducción no oficial): «Inhibidor de la dipeptidil peptidasa IV». Texto original en inglés: "Dipeptidyl peptidase IV inhibitor" ([ChEMBL CHEMBL1779710 (evogliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1779710), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, evogliptina pertenece a la clase de los inhibidores de la DPP-4 (gliptinas), que prolongan la acción de las incretinas y mejoran el control de la glucosa. Mecanísticamente, su aplicación a la nueva indicación es solo especulativa.

La opsismodisplasia es una displasia esquelética rara causada por mutaciones en el gen *INPPL1*, que afectan a SHIP2 y a la señalización de PI3K/insulina. El único vínculo posible con la inhibición de DPP-4 sería indirecto, a través del eje incretina/insulina. No se encontró respaldo mecanístico ni clínico directo.

El puntaje alto de TxGNN (0.9935) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni experimental. Debe interpretarse con cautela.

### Otras indicaciones predichas (para referencia)

| Rango | Enfermedad | Puntaje TxGNN | Nivel de Evidencia | Comentario |
|------|------|------|------|------|
| 2 | Síndrome de disfunción sensible a tiamina | 0.9932 | L5 | Sin vínculo mecanístico claro con la inhibición de DPP-4 |
| 3 | Síndrome de la persona rígida clásico | 0.9930 | L5 | Racional especulativo inmunomodulador (DPP-4/CD26 en linfocitos T) y asociación con autoinmunidad anti-GAD |
| 4 | Síndrome de extremidad rígida focal | 0.9930 | L5 | Variante focal del espectro anterior; mismo puntaje, que puede reflejar similitudes que el modelo TxGNN (deep learning) aprendió entre enfermedades relacionadas, no evidencia biológica |
| 5 | Lipodistrofia localizada inducida por fármacos | 0.9901 | L5 | Racional metabólico débil e indirecto |

---

## Informacion de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20188468 | SUGANON® | TABLETA RECUBIERTA | EVOGLIPTINA TARTRATO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

Fabricante: Eurofarma Colombia S.A.S.

<!-- review:begin co-lic-20261105-evogliptin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Fabricante: Eurofarma Colombia S.A.S. El único registro está cancelado, por lo que actualmente no hay producto vigente en el mercado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-evogliptin-1 -->

---

<!-- review:begin co-lf-20261225-evogliptin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Evogliptin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 1 |
| Descripción ATC | EVOGLIPTINA TARTRATO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-evogliptin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en las consultas realizadas, y tampoco hay contraindicaciones derivadas del grafo de conocimiento para este fármaco.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y con un vínculo mecanístico especulativo.

<!-- review:begin co-lic-20261105-evogliptin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y con un vínculo mecanístico especulativo. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-evogliptin-2 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones) para completar la evaluación de seguridad
- Confirmar el mecanismo de acción en DrugBank y analizar su conexión con la vía INPPL1/SHIP2/PI3K
- Realizar estudios preclínicos o de mecanismo que justifiquen la hipótesis en opsismodisplasia
- Aclarar la situación regulatoria y la viabilidad de comercialización en Colombia
- Considerar la necesidad clínica real, dado que se trata de una enfermedad ultrarrara, y si existen alternativas con mejor respaldo

<!-- review:begin co-lic-20261125b-evogliptin-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "(cancelación del registro)" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-evogliptin-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro está cancelado, por lo que actualmente no hay producto vigente en el mercado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1779710 (evogliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1779710) |
| 2026-11-25 | Eliminado: «(cancelación del registro)» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado como SUGANON®“ → figura en los datos del INVIMA como SUGANON® | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

