---
layout: default
title: Ivabradine
parent: Solo Predicción del Modelo (L5)
nav_order: 362
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Ivabradine: nueva indicación predicha, Hipertricosis (nivel de evidencia L5). Indicación original: Ivabradina"
monitor_inn: "ivabradine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ivabradine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Ivabradina: De Indicación Registrada (Ivabradina) a Hipertricosis
{: .text-alpha }

## Resumen en Una Frase

Ivabradina es un fármaco que cuenta con registros sanitarios en Colombia, y cuyo mecanismo conocido consiste en inhibir los canales HCN (corriente If) del nodo sinusal. El modelo TxGNN predice que podría ser efectivo para **hipertricosis**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

<!-- review:begin co-lic-20261105-ivabradine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ivabradina es un fármaco que cuenta con registros sanitarios en Colombia (actualmente cancelados), y cuyo mecanismo conocido consiste en inhibir los canales HCN (corriente If) del nodo sinusal." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ivabradine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ivabradina (el registro sanitario no detalla el texto de la indicación) |
| Nueva Indicación Predicha | Hipertricosis |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 8) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción original del fármaco. Según la información conocida, la ivabradina inhibe los canales HCN (corriente If) en el nodo sinusal, lo que reduce la frecuencia cardíaca.

La relación entre la indicación original (uso cardiovascular) y la hipertricosis es **débil**. No existe un vínculo establecido entre el bloqueo de los canales HCN y la regulación del crecimiento del cabello. Se ha mencionado que los canales HCN se expresan en tejidos asociados al folículo piloso, pero esto es especulativo.

El puntaje alto de TxGNN (0.9979) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas con la hipertricosis, no evidencia biológica. Las demás predicciones del modelo (síndrome de Ambras, malformaciones con componente dental o periodontal, síndromes con malformación de Dandy-Walker, anomalías genéticas del tallo piloso y síndrome nefrogénico de antidiuresis inapropiada) tampoco cuentan con respaldo mecanístico ni clínico.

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
| 19983733 | PROCORALAN 7.5 MG COMPRIMIDOS RECUBIERTOS | TABLETA CUBIERTA CON PELICULA | IVABRADINE | Vigente |
| 19983736 | PROCORALAN5 MG - COMPRIMIDOS RECUBIERTOS | TABLETA | IVABRADINE | Vigente |
| 20140528 | IVABEAT-5 | TABLETA RECUBIERTA | IVABRADINE | Vigente |
| 20140598 | IVABEAT7.5 | TABLETA RECUBIERTA | IVABRADINE | Vigente |
| 20178284 | IVAZYD ® 7.5 | TABLETA RECUBIERTA | IVABRADINE | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ivabradine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ivabradine los datos contienen 10 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 6 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | LES LABORATORIES SERVIER | 2 |
| Titular del registro | CIPLA LIMITED | 2 |
| Titular del registro | ANNORA PHARMA PRIVATE LIMITED | 2 |
| Titular del registro | LABORATORIOS LA SANTE S.A. | 1 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Descripción ATC | IVABRADINE | 8 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 8 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ivabradine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 138 interacciones en total. Entre las más relevantes de nivel **mayor** se encuentran:
  - Aprepitant
  - Claritromicina
  - Cobicistat
  - Cisaprida
  - Clotrimazol
  - Dolasetrón
  - Granisetrón
  - Levofloxacino
  - Ondansetrón
  - Palonosetrón
  - Papaverina

  Interacciones de nivel **moderado** incluyen famotidina, ranitidina, cimetidina, nizatidina, dexametasona, miconazol, metreleptina y troglitazona.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre la inhibición de canales HCN y la hipertricosis.

<!-- review:begin co-lic-20261105-ivabradine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre la inhibición de canales HCN y la hipertricosis. Además, ambos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ivabradine-2 -->

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y análisis mecanístico que justifique la relación con el crecimiento del cabello.
- Estudios preclínicos que evalúen el efecto de la inhibición de HCN en folículos pilosos.
- Revisión del prospecto del INVIMA para completar la información de advertencias y contraindicaciones.
- Evaluación de la viabilidad regulatoria, así como de la compatibilidad de vía de administración para la nueva indicación.
- Revisión de las interacciones de nivel mayor en caso de avanzar a fases posteriores.

<!-- review:begin co-lic-20261105-ivabradine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluación de la viabilidad regulatoria, dado que no hay registros vigentes en Colombia, así como de la compatibilidad de vía de administración para la nueva indicación." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ivabradine-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "(actualmente cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, ambos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

