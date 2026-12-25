---
layout: default
title: Agomelatine
parent: Solo Predicción del Modelo (L5)
nav_order: 31
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Agomelatine: nueva indicación predicha, Tortícolis paroxística benigna de la infancia (nivel de evidencia L5). Indicación original: AGOMELATINA"
monitor_inn: "Agomelatine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "neurotic disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type", "Keppen-Lubinsky syndrome"]
---

# Agomelatine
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

## Agomelatina: De Antidepresivo (AGOMELATINA) a Tortícolis Paroxística Benigna de la Infancia
{: .text-alpha }

## Resumen en Una Frase

Agomelatina es un antidepresivo que actúa sobre los receptores de melatonina (MT1/MT2) y serotonina (5-HT2C), registrado en Colombia bajo el nombre comercial Valdoxan®.
El modelo TxGNN predice que podría ser efectivo para **tortícolis paroxística benigna de la infancia**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | AGOMELATINA (el registro sanitario no detalla la indicación; el uso conocido es el trastorno depresivo mayor) |
| Nueva Indicación Predicha | Tortícolis paroxística benigna de la infancia |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Agomelatine es (traducción no oficial): «Agonista de los receptores de melatonina; antagonista del receptor de serotonina 2c (5-HT2c)». Texto original en inglés: "Melatonin receptor agonist; Serotonin 2c (5-HT2c) receptor antagonist" ([ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, agomelatina es agonista de los receptores de melatonina MT1 y MT2 y antagonista del receptor serotoninérgico 5-HT2C. Estos blancos también aparecen en los datos farmacológicos de interacciones (5-HT2A, 5-HT2B, 5-HT2C, MT1 y MT2).

**La predicción tiene una plausibilidad mecanística muy baja.** La tortícolis paroxística benigna de la infancia es un trastorno pediátrico autolimitado, a menudo asociado a variantes genéticas de canales iónicos (frecuentemente CACNA1A). No se identificó ninguna superposición con las vías melatoninérgicas o serotoninérgicas.

El puntaje alto del modelo (0.9996) refleja una predicción basada en la red de conocimiento, sin respaldo clínico o experimental. Debe interpretarse con cautela.

### Otras predicciones del modelo (contexto)

Estas candidatas se mencionan solo como contexto; no son el foco del informe:

| Indicación predicha | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|
| Agorafobia | 0.9995 | L5 | Plausibilidad indirecta por la actividad ansiolítica en ansiedad generalizada; sin evidencia específica |
| Trastorno neurótico | 0.9990 | L4 | Categoría amplia y antigua; solo una revisión general de antidepresivos |

Las predicciones restantes (síndrome de Ohdo y variantes, conjuntivitis leñosa, síndrome de Keppen-Lubinsky) son solo predicciones sin vínculo mecanístico ni evidencia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para tortícolis paroxística benigna de la infancia.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20014920 | VALDOXAN® 25 MG | COMPRIMIDO | AGOMELATINA | Vigente |
| 20120093 | ALODIL®25 MGTABLETARECUBIERTA | TABLETA RECUBIERTA | AGOMELATINA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-agomelatine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Agomelatine los datos contienen 2 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | COMPRIMIDO | 1 |
| Titular del registro | LES LABORATORIES SERVIER | 1 |
| Descripción ATC | AGOMELATINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-agomelatine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: la consulta se completó y devolvió 5 registros, todos de farmacología de blancos (no interacciones con otros medicamentos): receptores 5-HT2A, 5-HT2B, 5-HT2C, MT1 y MT2. No se identificaron interacciones medicamentosas con nivel de gravedad asignado.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura y carece de un vínculo mecanístico plausible con la enfermedad. No hay base para avanzar.

<!-- review:begin co-lic-20261105-agomelatine-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "La predicción no cuenta con ensayos clínicos ni literatura, carece de un vínculo mecanístico plausible con la enfermedad y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-agomelatine-1 -->

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) y una hipótesis biológica que relacione los receptores MT1/MT2/5-HT2C con la fisiopatología de la enfermedad
- Obtención y revisión del prospecto de INVIMA (advertencias y contraindicaciones), necesaria antes de cualquier evaluación de seguridad
- Búsqueda de evidencia preclínica o clínica específica para esta indicación
- Verificación del estado regulatorio de agomelatina en otras jurisdicciones
- Considerar priorizar las indicaciones dentro del área depresiva (melancolía, distimia), que tienen evidencia indirecta de nivel L4, aunque no constituyen reposicionamiento real al estar cerca de la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | «La predicción no cuenta con ensayos clínicos ni literatura, …» → «La predicción no cuenta con ensayos clínicos ni literatura y…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

