---
layout: default
title: Articaina
parent: Solo Predicción del Modelo (L5)
nav_order: 67
evidence_level: L5
indication_count: 4
drugbank_id: DB09009
monitor_inn: "Articaine"
predicted_indications: ["gout", "exostosis", "allergic asthma", "intrinsic asthma"]
last_modified_at: 2026-11-24
description: "Articaina: nueva indicación predicha, Gota (gout) (nivel de evidencia L5). Indicación original: EPINEFRINA"
---

# Articaina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Articaina: Gota (gout)
{: .text-alpha }

## Resumen en Una Frase

Articaína es un anestésico local de tipo amida que se usa en procedimientos odontológicos. El modelo TxGNN predice que podría ser efectivo para **Gota (gout)**, pero actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | EPINEFRINA; ARTICAINA COMBINACIONES |
| Nueva Indicación Predicha | Gota (gout) |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Articaina es (traducción no oficial): «Bloqueador de la subunidad alfa del canal de sodio». Texto original en inglés: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819), CC BY-SA 3.0; consultado el 2026-12-01). Por conocimiento general, la articaína es un anestésico local de tipo amida que bloquea los canales de sodio dependientes de voltaje y así interrumpe la conducción del impulso nervioso.

La gota se debe al depósito de cristales de urato y a una inflamación mediada por el inflamasoma NLRP3. No se identifica un vínculo mecanístico que respalde el uso de la articaína en esta enfermedad. Cualquier justificación, por ejemplo un efecto antiinflamatorio local derivado del bloqueo de canales de sodio, sería especulativa.

El puntaje alto (0,9958) es solo una predicción computacional. No hay estudios que lo confirmen, por lo que debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la gota.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19987519 | ARTHEEK(R) ARTICAINA AL 4% CON EPINEFRINA 1:100.000 | SOLUCION INYECTABLE | EPINEFRINA | Vigente |
| 20002907 | SEPTANEST® ADRENALINEE AU 1/100.000 | SOLUCION INYECTABLE | ARTICAINA COMBINACIONES | Vigente |
| 20087089 | ARTHEEK SP® | SOLUCION INYECTABLE | ARTICAINA COMBINACIONES | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261201s-articaina-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Los tres registros sanitarios están vigentes." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-articaina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional, sin ensayos clínicos ni literatura sobre la gota, y no hay un vínculo mecanístico plausible. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica que conecte el bloqueo de canales de sodio con la inflamación por cristales de urato
- Estudios preclínicos que respalden la hipótesis
- Información de seguridad del prospecto (advertencias y contraindicaciones) de los registros sanitarios de INVIMA
- Evaluación de la compatibilidad de la vía de administración, ya que los productos disponibles son soluciones inyectables de uso odontológico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | „Los tres registros … están vigentes“ → eliminado | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

