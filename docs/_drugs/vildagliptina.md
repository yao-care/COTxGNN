---
layout: default
title: Vildagliptina
parent: Solo Predicción del Modelo (L5)
nav_order: 863
evidence_level: L5
indication_count: 9
drugbank_id: DB04876
monitor_inn: "Vildagliptin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-22
description: "Vildagliptina: nueva indicación predicha, Síndrome de extremidad rígida focal (focal stiff limb syndrome) (nivel de evidencia L5). Indicación original: VILDAGLIPTINA"
---

# Vildagliptina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Vildagliptina: Síndrome de extremidad rígida focal (focal stiff limb syndrome)
{: .text-alpha }

## Resumen en Una Frase

Vildagliptina es un inhibidor de la dipeptidil peptidasa-4 (DPP-4) que se comercializa en Colombia en presentaciones solas y en combinación con metformina.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de extremidad rígida focal (focal stiff limb syndrome)**, con un puntaje de 0.9988.
Actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | VILDAGLIPTINA; METFORMINA / VILDAGLIPTINA |
| Nueva Indicación Predicha | Síndrome de extremidad rígida focal (focal stiff limb syndrome) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Vildagliptina es (traducción no oficial): «Inhibidor de la dipeptidil peptidasa IV». Texto original en inglés: "Dipeptidyl peptidase IV inhibitor" ([ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703), CC BY-SA 3.0; consultado el 2026-12-21). Por conocimiento general, la vildagliptina inhibe la DPP-4, con lo que aumenta los niveles de GLP-1 y GIP y favorece la secreción de insulina dependiente de glucosa, además de reducir la secreción de glucagón.

No se identifica un vínculo mecanístico plausible entre este mecanismo y la fisiopatología del síndrome de extremidad rígida focal, un trastorno relacionado con la rigidez muscular y, en su espectro, con alteraciones de la inhibición GABAérgica y autoinmunidad. El mismo puntaje (0.9988) lo comparte el síndrome de la persona rígida clásico, lo que sugiere que la predicción puede deberse a la similitud entre enfermedades y no a una relación terapéutica real. Una posible explicación es la frecuente coexistencia de este espectro con diabetes tipo 1, lo cual es una comorbilidad y no evidencia de beneficio.

En resumen, la predicción no cuenta con respaldo mecanístico, clínico ni bibliográfico en los datos disponibles y debe tomarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Se registran al menos 20 registros sanitarios (la lista puede ser parcial). Hay 17 vigentes y comercializados, y 3 vigentes sin comercializar. Los productos incluyen presentaciones de vildagliptina sola y combinadas con metformina; la evaluación aquí se refiere únicamente a la vildagliptina como principio activo individual.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19988550 | GALVUS® 50 MG COMPRIMIDOS | TABLETA | VILDAGLIPTINA | Vigente |
| 19998393 | GALVUS® MET COMPRIMIDO RECUBIERTO CON PELICULA 50 MG/850 MG | TABLETA CUBIERTA CON PELICULA | METFORMINA / VILDAGLIPTINA | Vigente |
| 19998394 | GALVUS® MET COMPRIMIDOS RECUBIERTOS CON PELICULA 50 MG /1000 MG | TABLETA CUBIERTA CON PELICULA | METFORMINA / VILDAGLIPTINA | Vigente |
| 20003706 | GALVUS® MET 50/500 COMPRIMIDOS RECUBIERTOS CON PELICULA | TABLETA RECUBIERTA | METFORMINA / VILDAGLIPTINA | Vigente |
| 20193049 | VILZER | TABLETA | VILDAGLIPTINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo, sin ensayos clínicos, sin literatura que estudie la enfermedad y sin un vínculo mecanístico plausible. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Evidencia preclínica o clínica que estudie directamente el síndrome de extremidad rígida focal
- Revisión del prospecto de INVIMA para advertencias y contraindicaciones
- Verificar si el puntaje compartido con el síndrome de la persona rígida clásico refleja un artefacto de similitud entre enfermedades

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL142703 (vildagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142703) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

