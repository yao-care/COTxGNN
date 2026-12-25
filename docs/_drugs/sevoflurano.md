---
layout: default
title: Sevoflurano
parent: Solo Predicción del Modelo (L5)
nav_order: 757
evidence_level: L5
indication_count: 10
drugbank_id: DB01236
monitor_inn: "Sevoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
last_modified_at: 2026-12-22
description: "Sevoflurano: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). Indicación original: SEVOFLURANO"
---

# Sevoflurano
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

## Sevoflurano: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Sevoflurano es un anestésico general inhalatorio que se comercializa en Colombia en solución para inhalación.
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal (Prinzmetal angina)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata únicamente de una señal del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | SEVOFLURANO |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Sevoflurano es (traducción no oficial): «Modulador positivo del receptor de glicina (alfa-1/beta); modulador alostérico positivo del receptor GABA-A, canal aniónico; activador del miembro 10 de la subfamilia K de canales de potasio; activador del miembro 18 de la subfamilia K de canales de potasio». Texto original en inglés: "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0; consultado el 2026-12-21). Se sabe que es un anestésico volátil de uso hospitalario, administrado por inhalación bajo supervisión anestésica.

Los anestésicos volátiles como el sevoflurano tienen efectos vasodilatadores y de modulación de los canales de calcio. En teoría, esto podría relacionarse con el vasoespasmo coronario que caracteriza a la angina de Prinzmetal. Sin embargo, esta hipótesis es especulativa y no está respaldada por ninguna evidencia recuperada.

Además, un anestésico general inhalatorio es poco práctico para un tratamiento crónico o ambulatorio de la angina. La predicción debe considerarse solo una señal para generar hipótesis, no una indicación sustentada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19975402 | SEVOFLURANO | SOLUCION PARA INHALACION | SEVOFLURANO | Vigente |
| 20214787 | SEVOFLURANO 250 ML | SOLUCION PARA INHALACION | SEVOFLURANO | Vigente |
| 58816 | SEVORANE® | SOLUCION PARA INHALACION | SEVOFLURANO | Vigente |
| 20273416 | SOJOURN® | SOLUCION PARA INHALACION | SEVOFLURANO | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-sevoflurano-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sevoflurano los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA INHALACION | 4 |
| Titular del registro | BAXTER HEALTHCARE CORPORATION | 1 |
| Titular del registro | NORSTRAY & NUART S.A.S. | 1 |
| Titular del registro | ABBVIE S.A.S. | 1 |
| Titular del registro | PIRAMAL CRITICAL CARE. INC. | 1 |
| Descripción ATC | SEVOFLURANO | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sevoflurano-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (puntaje 0,9978), sin ensayos clínicos ni literatura, y el uso de un anestésico inhalatorio para una enfermedad crónica es poco práctico.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto.
- Estudios preclínicos o clínicos que evalúen directamente el efecto sobre el vasoespasmo coronario.
- Evaluar la viabilidad de la vía de administración para un uso crónico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

