---
layout: default
title: Amylmetacresol
parent: Solo Predicción del Modelo (L5)
nav_order: 57
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Amylmetacresol: nueva indicación predicha, Síndrome de la cauda equina (nivel de evidencia L5). Indicación original: Dicloro­bencil alcohol"
monitor_inn: "amylmetacresol"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "ciliary body disease", "panuveitis (disease)", "iris disease", "infectious anterior uveitis", "uveitis", "ciliary body cancer", "benign neoplasm of ciliary body"]
---

# Amylmetacresol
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

## Amilmetacresol: De Dicloro­bencil Alcohol (antiséptico orofaríngeo) a Síndrome de la Cauda Equina
{: .text-alpha }

## Resumen en Una Frase

Amilmetacresol es un antiséptico utilizado en pastillas para la garganta; en Colombia su registro (ADVITABS® tabletas) figura con la indicación "dicloro­bencil alcohol".
El modelo TxGNN predice que podría ser efectivo para **síndrome de la cauda equina**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dicloro­bencil alcohol (según el registro INVIMA) |
| Nueva Indicación Predicha | Síndrome de la cauda equina |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, amilmetacresol es un antiséptico que se usa en pastillas para la garganta, normalmente junto con alcohol dicloro­bencílico, y su uso se limita a la mucosa orofaríngea.

Con la información compilada, **no se identifica un vínculo mecanístico plausible** con el síndrome de la cauda equina. Esta es una condición neurológica compresiva que se maneja principalmente con cirugía, y un antiséptico de uso local no tiene una justificación terapéutica evidente. El puntaje alto de TxGNN (0.9999) es solo una predicción computacional y no está respaldado por evidencia clínica ni bibliográfica.

Otras predicciones del modelo muestran el mismo patrón. Las principales son vejiga neurogénica (término obsoleto en la ontología), síndrome del intestino irritable, y varias enfermedades oculares (cuerpo ciliar, panuveítis, enfermedad del iris, uveítis). Para el intestino irritable existe solo un vínculo especulativo: se ha propuesto un efecto tipo anestésico local (bloqueo de canales de sodio), pero el uso en pastillas implica una exposición sistémica o intestinal mínima. Para las indicaciones oculares no hay datos de seguridad ni de penetración, y los antisépticos fenólicos podrían ser irritantes o tóxicos en el ojo.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20209766 | ADVITABS® TABLETAS | TABLETA | DICLOROBENZIL ALCOHOL | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

El fabricante es HALEON COLOMBIA S.A.S.

<!-- review:begin co-lic-20261105-amylmetacresol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El fabricante es HALEON COLOMBIA S.A.S. No hay registros vigentes en el país." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-amylmetacresol-1 -->

---

<!-- review:begin co-lf-20261225-amylmetacresol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Amylmetacresol los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | HALEON COLOMBIA S.A.S | 1 |
| Descripción ATC | DICLOROBENZIL ALCOHOL | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-amylmetacresol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas para este fármaco en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5): no hay ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible.

<!-- review:begin co-lic-20261105-amylmetacresol-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "La predicción se basa únicamente en el modelo (nivel L5): no hay ensayos clínicos ni literatura, no existe un vínculo mecanístico plausible, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25: se restituyó la conjunción que se perdió al eliminar el último elemento de la enumeración. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-amylmetacresol-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank)
- Prospecto de INVIMA con advertencias y contraindicaciones, necesario para el tamizaje de seguridad
- Evidencia preclínica o clínica que justifique un vínculo con la nueva indicación
- Evaluación de compatibilidad de vía de administración (la forma oral actual es una pastilla de acción local)
- Considerar priorizar otras indicaciones o fármacos con mayor sustento, dado que ninguna de las 10 predicciones principales tiene evidencia de apoyo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "No hay registros vigentes en el país" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | «La predicción se basa únicamente en el modelo (nivel L5): no…» → «La predicción se basa únicamente en el modelo (nivel L5): no…» | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

