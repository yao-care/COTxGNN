---
layout: default
title: Avibactam
parent: Solo Predicción del Modelo (L5)
nav_order: 79
evidence_level: L5
indication_count: 4
monitor_inn: "avibactam"
predicted_indications: ["ureter tuberculosis", "urinary schistosomiasis", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
last_modified_at: 2026-11-25
description: "Avibactam: nueva indicación predicha, Tuberculosis del uréter (ureter tuberculosis) (nivel de evidencia L5). Indicación original: CEFTAZIDIMA E INHIBIDOR DE BETALACTAMASA"
---

# Avibactam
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

## Avibactam: Tuberculosis del uréter (ureter tuberculosis)
{: .text-alpha }

## Resumen en Una Frase

Avibactam es un inhibidor de betalactamasas que se utiliza únicamente en combinación con ceftazidima (producto ZAVICEFTA) para el tratamiento de infecciones bacterianas.
El modelo TxGNN predice que podría ser efectivo para **tuberculosis del uréter**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFTAZIDIMA E INHIBIDOR DE BETALACTAMASA |
| Nueva Indicación Predicha | Tuberculosis del uréter (ureter tuberculosis) |
| Puntaje de Predicción TxGNN | 0.9911 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Avibactam es (traducción no oficial): «Inhibidor de la betalactamasa TEM bacteriana». Texto original en inglés: "Bacterial beta-lactamase TEM inhibitor" ([ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, avibactam es un inhibidor de betalactamasas de la familia de los diazabiciclooctanos, que se usa solo junto con ceftazidima y no tiene actividad antibacteriana intrínseca relevante frente a la mayoría de los organismos.

El vínculo con la tuberculosis del uréter es débil y especulativo. Algunos trabajos de laboratorio (in vitro) sugieren que avibactam puede inhibir la betalactamasa BlaC de *Mycobacterium tuberculosis*, lo que en teoría podría restaurar la actividad de los betalactámicos. Sin embargo, es una observación de laboratorio, sin respaldo de datos clínicos en tuberculosis del tracto urinario.

Es probable que el puntaje alto del modelo se deba a la asociación en la red de conocimiento con indicaciones de infección urinaria, y no a la biología de la tuberculosis. Por ello, el puntaje debe interpretarse con mucha cautela.

Otras predicciones del modelo, con la misma ausencia de evidencia, son:
- **Esquistosomiasis urinaria** (0.9906): no se identificó un vínculo mecanístico plausible; probablemente refleja el contexto urinario compartido.
- **Síndrome de hiperviscosidad policlonal** (0.9901): sin vínculo mecanístico; probable artefacto del modelo TxGNN (aprendizaje profundo).
- **Hiperamilasemia** (0.9901): es un hallazgo de laboratorio, no una enfermedad tratable con un inhibidor antibacteriano; posible relación espuria o señal de evento adverso.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20157002 | ZAVICEFTA | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTAZIDIMA E INHIBIDOR DE BETALACTAMASA | Vigente |
| 20302121 | CEFTAZIDIMA+AVIBACTAM 2G + 0.5G / VIAL. POLVO PARA SOLUCION PARA INFUSION | SOLUCIÓN PARA INFUSIÓN | CEFTAZIDIMA E INHIBIDOR DE BETALACTAMASA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-avibactam-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Avibactam los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | SOLUCIÓN PARA INFUSIÓN | 1 |
| Titular del registro | PFIZER S.A.S. | 1 |
| Titular del registro | GPC PHARMA S.A.S. | 1 |
| Descripción ATC | CEFTAZIDIMA E INHIBIDOR DE BETALACTAMASA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-avibactam-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie esta enfermedad con avibactam; la predicción se apoya solo en el modelo (nivel L5) y el vínculo mecanístico es especulativo. Además, avibactam se usa exclusivamente en combinación con ceftazidima.

**Para avanzar se necesita:**
- Datos del mecanismo de acción desde DrugBank
- Prospecto de INVIMA con advertencias y contraindicaciones
- Estudios preclínicos que confirmen la actividad frente a *M. tuberculosis* (inhibición de BlaC) en el contexto urinario
- Evidencia clínica o ensayos en tuberculosis genitourinaria antes de considerar cualquier avance

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

