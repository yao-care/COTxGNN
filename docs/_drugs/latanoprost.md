---
layout: default
title: Latanoprost
parent: Solo Predicción del Modelo (L5)
nav_order: 383
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
monitor_inn: "LATANOPROST"
predicted_indications: ["visceral calciphylaxis", "hypotrichosis simplex of the scalp", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "congenital hypotrichosis milia", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis"]
description: "Latanoprost: nueva indicación predicha, Visceral calciphylaxis (nivel de evidencia L5). Indicación original: LATANOPROST"
---

# Latanoprost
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

## Latanoprost: Visceral calciphylaxis
{: .text-alpha }

## Resumen en Una Frase

Latanoprost es un análogo de la prostaglandina F2-alfa que se comercializó en Colombia como solución oftálmica; los registros sanitarios consultados no detallan el texto de la indicación aprobada.
El modelo TxGNN (aprendizaje profundo) predice que podría ser efectivo para **calcifilaxia visceral**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LATANOPROST |
| Nueva Indicación Predicha | Visceral calciphylaxis |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Latanoprost (traducción no oficial): «El latanoprost es un análogo de la prostaglandina F 2α que se cree que reduce la presión intraocular (PIO) al aumentar el drenaje del humor acuoso. Los estudios en animales y en seres humanos sugieren que el principal mecanismo de acción es el aumento del drenaje uveoescleral.» Texto original en inglés: "Latanoprost is a prostaglandin F 2α analogue that is believed to reduce the intraocular pressure (IOP) by increasing the outflow of aqueous humor. Studies in animals and man suggest that the main mechanism of action is increased uveoscleral outflow." ([DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded), versión del 2025-12-18; consultado el 2026-11-19). Según la información conocida, latanoprost es un análogo de la prostaglandina F2-alfa que reduce la presión intraocular al aumentar el drenaje uveoescleral del humor acuoso.

Además, las formas congénitas o hereditarias primarias de glaucoma suelen manejarse quirúrgicamente, lo que limita el papel potencial de un tratamiento tópico como terapia principal.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19918936 | XALACOM GOTAS OFTALMICAS | SOLUCION OFTALMICA | TIMOLOL COMBINACIONES | Vigente |
| 19947216 | LATANOX® | SOLUCION OFTALMICA | LATANOPROST | Vigente |
| 19949566 | GAAP OFTENO® | SOLUCION OFTALMICA | LATANOPROST | Vigente |
| 20134226 | KAIROS PF® SOLUCIÓN OFTÁLMICA | SOLUCION OFTALMICA | LATANOPROST | Vigente |
| 213704 | XALATAN ® 50 MCG / ML SOLUCION OFTALMICA | SOLUCION OFTALMICA | LATANOPROST | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Enfermedades con posible contraindicación según el grafo de conocimiento** (no proviene del prospecto): uveítis, enfermedad del iris, enfermedad del cuerpo ciliar, panuveítis, edema macular retiniano, edema macular quístico, iritis y conjuntivitis (incluida la conjuntivitis contagiosa aguda).
- **Interacciones farmacológicas**: la consulta identificó 100 posibles interacciones, pero ninguna tiene nivel de gravedad clasificado. Algunos fármacos listados son calcitriol, glimepirida, doxiciclina, clotrimazol, lansoprazol, cimetidina, atropina, pantoprazol, mesalazina, acarbosa, morfina, metformina, omeprazol, sucralfato, rosiglitazona, vancomicina, lactulosa, triamcinolona, prednisona y simvastatina. Su relevancia clínica no está confirmada.

Consultar el prospecto para las advertencias y contraindicaciones oficiales.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura. Además, se solapa con el uso ya conocido del fármaco en glaucoma.

<!-- review:begin co-lic-20261105-latanoprost-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, se solapa con el uso ya conocido del fármaco en glaucoma, y ambos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-latanoprost-1 -->

**Para avanzar se necesita:**
- Confirmar el texto de la indicación aprobada y las advertencias y contraindicaciones en los prospectos de INVIMA.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda bibliográfica específica sobre latanoprost en glaucoma hereditario o congénito primario.
- Aclarar si existe algún producto vigente en Colombia y evaluar la viabilidad regulatoria.
- Evaluar si la indicación aporta valor frente al uso ya establecido en glaucoma.

<!-- review:begin co-lic-20261105-latanoprost-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar si existe algún producto vigente en Colombia (actualmente no hay registros vigentes) y evaluar la viabilidad regulatoria." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-latanoprost-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y ambos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "(actualmente no hay registros vigentes)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

