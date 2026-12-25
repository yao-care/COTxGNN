---
layout: default
title: Acetic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 24
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Acetic Acid: nueva indicación predicha, Trastorno post-bacteriano (post-bacterial disorder) (nivel de evidencia L5). Indicación original: Ácido acético"
monitor_inn: "acetic acid"
predicted_indications: ["post-bacterial disorder", "postinfectious vasculitis", "post-infectious syndrome", "Chagas cardiomyopathy", "infective urethral stricture", "infection-related hemolytic uremic syndrome", "drug-induced osteoporosis", "pityriasis simplex", "tinea corporis"]
---

# Acetic Acid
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

## Ácido acético: De ácido acético tópico (ducha vaginal) a Trastorno post-bacteriano
{: .text-alpha }

## Resumen en Una Frase

El ácido acético es un compuesto que, según el único registro sanitario colombiano disponible, se comercializó como solución tópica de uso vaginal (ducha vaginal con vinagre).
El modelo TxGNN predice que podría ser efectivo para **trastorno post-bacteriano**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.
La predicción se apoya únicamente en el puntaje del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ácido acético |
| Nueva Indicación Predicha | Trastorno post-bacteriano (post-bacterial disorder) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetic Acid (traducción no oficial): «El ácido acético es antibacteriano y antifúngico; el propilenglicol es hidrófilo y proporciona una baja tensión superficial; el cloruro de bencetonio es un agente tensioactivo que favorece el contacto de la solución con los tejidos.» Texto original en inglés: "Acetic acid is antibacterial and antifungal; propylene glycol is hydrophilic and provides a low surface tension; benzethonium chloride is a surface active agent that promotes contact of the solution with tissues." ([DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d), versión del 2026-03-18; consultado el 2026-11-19). Según la información conocida, el ácido acético tiene propiedades antibacterianas y antisépticas (acidificación del medio), pero no hay datos que expliquen su acción frente a un trastorno post-bacteriano.

La relación entre la indicación original (uso tópico antiséptico/acidificante) y la nueva indicación es especulativa. Un trastorno post-bacteriano se refiere a secuelas posteriores a una infección, y no existe un vínculo mecanístico documentado entre el ácido acético y ese tipo de secuelas.

Por lo tanto, la predicción debe considerarse una hipótesis generada por el modelo, sin respaldo clínico ni bibliográfico.

### Otras predicciones y hallazgo relevante

Entre las demás indicaciones predichas, **tinea corporis** (puntaje 0.9925) es la única con literatura relacionada y nivel de evidencia L4. Esa literatura es mayoritariamente histórica (décadas de 1940 y 1950, sobre tinea capitis y epidermofitosis del pie) o indirecta (modelos in vitro de onicomicosis), y no hay ensayos modernos controlados. Su plausibilidad se basa en la acidificación de la piel y la alteración de la membrana fúngica. Se considera una línea de investigación, no una recomendación.

Las demás predicciones (vasculitis postinfecciosa, síndrome postinfeccioso, cardiomiopatía de Chagas, estenosis uretral infecciosa, síndrome urémico hemolítico asociado a infección, osteoporosis inducida por fármacos y pitiriasis simple) tampoco cuentan con ensayos clínicos y carecen de un mecanismo plausible o bien documentado.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (trastorno post-bacteriano).

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20019826 | DUCHA VAGINAL INTIMA AZUL - VINAGRE | SOLUCION TOPICA | ACIDO ACETICO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-acetic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Acetic Acid los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION TOPICA | 1 |
| Titular del registro | INTERNACIONAL DE PERFUMERÍAS Y ESPECIALIDADES FARMACEUTICAS S.A.S. - IPEF S.A.S. | 1 |
| Descripción ATC | ACIDO ACETICO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-acetic_acid-1 -->

## Consideraciones de Seguridad

- **Señal de seguridad (literatura relacionada con tinea corporis)**: un reporte de casos describe quemaduras por remedios caseros con uso tópico no controlado de ácidos concentrados (PMID 37256034), lo que advierte sobre los riesgos de concentraciones inadecuadas.
- **Contraindicaciones según el grafo de conocimiento del modelo** (no provienen del prospecto): porfiria hereditaria, enfermedad del metabolismo de las porfirinas, porfiria, infección por herpes simple y herpes zóster geniculado.

No se encontraron interacciones farmacológicas registradas. Consultar el prospecto para información de seguridad adicional.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para trastorno post-bacteriano se basa únicamente en el puntaje del modelo, sin ensayos ni literatura. La indicación de tinea corporis podría explorarse como pregunta de investigación, pero su evidencia es histórica e indirecta.

<!-- review:begin co-lic-20261105-acetic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para trastorno post-bacteriano se basa únicamente en el puntaje del modelo, sin ensayos ni literatura, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-acetic_acid-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente no disponible
- Obtener datos del mecanismo de acción desde DrugBank
- Realizar una revisión de literatura específica sobre ácido acético y secuelas post-bacterianas
- Si se desea explorar tinea corporis: estudios in vitro y ensayos controlados modernos con concentraciones y formulaciones definidas, y evaluación de seguridad cutánea
- Evaluar la compatibilidad de la vía de administración con la nueva indicación

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

