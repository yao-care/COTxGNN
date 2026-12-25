---
layout: default
title: Polidocanol
parent: Evidencia Alta (L1-L2)
nav_order: 522
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "POLIDOCANOL"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding", "Immunoerythromyeloid hypoplasia", "pigmented paravenous retinochoroidal atrophy", "progressive bifocal chorioretinal atrophy", "X-linked retinal dysplasia", "monosomy X", "cone dystrophy", "oligocone trichromacy", "retinoschisis of fovea"]
description: "Polidocanol: nueva indicación predicha, Esophageal varices with bleeding (nivel de evidencia L1). Indicación original: POLIDOCANOL"
---

# Polidocanol
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **10** 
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

## Polidocanol: Esophageal varices with bleeding
{: .text-alpha }

## Resumen en Una Frase

Polidocanol es un agente esclerosante que cuenta con registros sanitarios en Colombia, pero cuyo texto de indicación aprobada no detalla un uso clínico específico.
El modelo TxGNN predice que podría ser efectivo para **várices esofágicas con sangrado**,
con **0 ensayos clínicos registrados** y **20 publicaciones** que actualmente respaldan esta dirección.

<!-- review:begin co-lic-20261105-polidocanol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Polidocanol es un agente esclerosante que cuenta con registros sanitarios en Colombia (actualmente cancelados), pero cuyo texto de indicación aprobada no detalla un uso clínico específico." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polidocanol-2 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | POLIDOCANOL |
| Nueva Indicación Predicha | Esophageal varices with bleeding |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L1 (según la clasificación de los datos compilados; ver nota en la sección de literatura) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Polidocanol (traducción no oficial): «El principio activo de Asclera es el polidocanol. El polidocanol es un agente esclerosante que daña localmente el endotelio de los vasos sanguíneos. Cuando se inyecta por vía intravenosa, el polidocanol induce daño endotelial. A continuación, las plaquetas se agregan en el sitio del daño y se adhieren a la pared venosa.» Texto original en inglés: "The active ingredient of Asclera is polidocanol. Polidocanol is a sclerosing agent that locally damages the endothelium of blood vessels. When injected intravenously, polidocanol induces endothelial damage. Platelets then aggregate at the site of damage and attach to the venous wall." ([DailyMed: Asclera (polidocanol) prescribing information, Methapharm, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb1f342b-5352-4059-a0b2-e60fd652fd28), versión del 2025-07-16; consultado el 2026-11-19). Según el conocimiento establecido en la literatura, polidocanol es un esclerosante de tipo detergente que daña el endotelio vascular, provocando trombosis y fibrosis del vaso en el que se inyecta.

La escleroterapia endoscópica de várices esofágicas aplica directamente este mecanismo para obliterar las várices que sangran. Por ello, la predicción del modelo es mecanísticamente coherente. Cabe señalar que no se trata de una señal novedosa de reposicionamiento: es un uso clínico ya establecido (incluido el uso fuera de indicación en algunas regiones) y descrito en publicaciones desde la década de 1980.

<!-- review:begin co-lic-20261031-polidocanol-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Dado que el mercado colombiano muestra únicamente registros cancelados, debe verificarse la disponibilidad real del producto antes de cualquier plan de uso." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-polidocanol-1 -->

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se priorizan los estudios aleatorizados, seguidos de revisiones y otros diseños.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9255525](https://pubmed.ncbi.nlm.nih.gov/9255525/) | 1997 | ECA | Endoscopy | Estudio prospectivo de cianoacrilato con polidocanol, o polidocanol solo, en el manejo de urgencia y a largo plazo de várices esofágicas en cirróticos |
| [10385713](https://pubmed.ncbi.nlm.nih.gov/10385713/) | 1999 | ECA | Gastrointest Endosc | Ligadura frente a ligadura combinada con escleroterapia en várices esofágicas con sangrado |
| [2693076](https://pubmed.ncbi.nlm.nih.gov/2693076/) | 1989 | ECA | Endoscopy | Etanolamina vs. polidocanol en erradicación de várices (81% vs. 64%, sin diferencia significativa) |
| [29473522](https://pubmed.ncbi.nlm.nih.gov/29473522/) | 2017 | Revisión | Curr Clin Pharmacol | Revisión basada en evidencia de usos fuera de indicación de polidocanol |
| [32517718](https://pubmed.ncbi.nlm.nih.gov/32517718/) | 2020 | Revisión sistemática | BMC Gastroenterol | Riesgo de resangrado de várices gastroesofágicas tras tratamiento inicial con cianoacrilato |
| [7942715](https://pubmed.ncbi.nlm.nih.gov/7942715/) | 1994 | Metaanálisis | Am J Gastroenterol | Escleroterapia endoscópica profiláctica y su efecto sobre la supervivencia |
| [36509625](https://pubmed.ncbi.nlm.nih.gov/36509625/) | 2023 | Cohorte | Arch Pediatr | Escleroterapia con polidocanol para várices cardiales en niños y adolescentes |
| [10434360](https://pubmed.ncbi.nlm.nih.gov/10434360/) | 1999 | Comparativo | J UOEH | Ligadura endoscópica vs. escleroterapia con polidocanol: hemostasia 100% en ambos; resangrado 40.0% vs. 29.6% |
| [6609102](https://pubmed.ncbi.nlm.nih.gov/6609102/) | 1984 | Cohorte (eventos adversos) | Gut | Estenosis o disfagia en 59% de 34 pacientes tras escleroterapia con polidocanol al 3% |
| [20737152](https://pubmed.ncbi.nlm.nih.gov/20737152/) | 2011 | Serie de casos | Eur Radiol | Escleroterapia con espuma de polidocanol en BRTO para várices gástricas fúndicas |

**Nota:** los tres ECA citados son de tamaño modesto y antiguos, y evalúan en su mayoría el esclerosante dentro de estrategias endoscópicas; la guía actual favorece la ligadura con bandas. Por ello el nivel L1 debe interpretarse con cautela.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20017789 | ETOXIVEN ® 1% | SOLUCION INYECTABLE | POLIDOCANOL | Vigente |
| 20018886 | ETOXIVEN® 3% | SOLUCION INYECTABLE | POLIDOCANOL | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-polidocanol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Polidocanol los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | FRANCO ARANGO & CIA S.A.S | 2 |
| Descripción ATC | POLIDOCANOL | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-polidocanol-1 -->

## Consideraciones de Seguridad

- **Eventos adversos descritos en la literatura:** tras escleroterapia endoscópica con polidocanol al 3% se observaron estenosis esofágica o disfagia en 59% de los pacientes de una cohorte (20 de 34). Se describe además riesgo de ulceración, y la escleroterapia puede agravar la hipertensión portal al suprimir cortocircuitos portosistémicos.

No se dispone de datos de interacciones farmacológicas en la información compilada. Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La escleroterapia con polidocanol para várices esofágicas con sangrado tiene respaldo en varios estudios aleatorizados y cohortes, y es un uso clínico ya establecido.

<!-- review:begin co-lic-20261105-polidocanol-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La escleroterapia con polidocanol para várices esofágicas con sangrado tiene respaldo en varios estudios aleatorizados y cohortes, y es un uso clínico ya establecido. Sin embargo, los registros colombianos están cancelados, no hay ensayos clínicos registrados y la práctica actual prefiere la ligadura con bandas, por lo que se requieren salvaguardas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polidocanol-3 -->

**Para avanzar se necesita:**
- Verificar la disponibilidad comercial y el estado regulatorio vigente del producto en Colombia
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones)
- Confirmar el mecanismo de acción en DrugBank
- Definir un plan de monitoreo de eventos adversos (estenosis, ulceración, resangrado) y comparar frente a la ligadura con bandas
- Otras indicaciones predichas (por ejemplo, várices sin sangrado) presentan evidencia indirecta (L3) y se consideran preguntas de investigación; las predichas de rango inferior (enfermedades retinianas, monosomía X, entre otras) carecen de evidencia y de plausibilidad mecanística, por lo que se recomienda mantenerlas en espera (Hold)

<!-- review:begin co-lic-20261105-polidocanol-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la disponibilidad comercial y el estado regulatorio vigente del producto en Colombia (ambos registros están cancelados)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-polidocanol-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Dado que el mercado colombiano muestra únicamente registros cancelados, debe verificarse la disponibilidad real del producto antes de cualqu" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "(actualmente cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Sin embargo, los registros colombianos están cancelados, no hay ensayos clínicos registrados y la práctica actual prefiere la ligadura con b" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "(ambos registros están cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Asclera (polidocanol) prescribing information, Methapharm, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb1f342b-5352-4059-a0b2-e60fd652fd28) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

