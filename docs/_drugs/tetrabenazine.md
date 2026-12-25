---
layout: default
title: Tetrabenazine
parent: Solo Predicción del Modelo (L5)
nav_order: 620
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tetrabenazine: nueva indicación predicha, Enfermedad renal poliquística tipo 3 con o sin enfermedad hepática poliquística (nivel de evidencia L5). Indicación original: Tetrabenazina"
monitor_inn: "Tetrabenazine"
predicted_indications: ["polycystic kidney disease 3 with or without polycystic liver disease", "renal-hepatic-pancreatic dysplasia", "Joubert syndrome with renal defect", "karyomegalic interstitial nephritis", "thoracic malformation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "acute intermittent porphyria", "adult familial nephronophthisis-spastic quadriparesia syndrome", "atypical glycine encephalopathy", "congenital disorder of glycosylation with defective fucosylation"]
---

# Tetrabenazine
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

## Tetrabenazina: De Tetrabenazina (indicación registrada sin detalle) a Enfermedad Renal Poliquística tipo 3 con o sin Enfermedad Hepática Poliquística
{: .text-alpha }

## Resumen en Una Frase

Tetrabenazina es un inhibidor del transportador vesicular de monoaminas (VMAT), usado principalmente para tratar trastornos hipercinéticos como la corea de la enfermedad de Huntington, el síndrome de Tourette y la discinesia tardía.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal poliquística tipo 3 con o sin enfermedad hepática poliquística**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tetrabenazina (el registro sanitario no detalla la indicación; el uso clínico conocido es el de trastornos hipercinéticos) |
| Nueva Indicación Predicha | Enfermedad renal poliquística tipo 3 con o sin enfermedad hepática poliquística |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tetrabenazine (traducción no oficial): «Se desconoce el mecanismo preciso por el cual XENAZINE (tetrabenazina) ejerce sus efectos antikoreicos, pero se cree que está relacionado con su efecto como agente depletor reversible de monoaminas (como dopamina, serotonina, norepinefrina e histamina) de las terminaciones nerviosas. La tetrabenazina inhibe de forma reversible el transportador vesicular de monoaminas humano tipo 2 (VMAT2) (K i ≈ 100 nM), lo que da lugar a una disminución de la captación de monoaminas en las vesículas sinápticas y a la depleción de los depósitos de monoaminas.» Texto original en inglés: "The precise mechanism by which XENAZINE (tetrabenazine) exerts its anti-chorea effects is unknown but is believed to be related to its effect as a reversible depletor of monoamines (such as dopamine, serotonin, norepinephrine, and histamine) from nerve terminals. Tetrabenazine reversibly inhibits the human vesicular monoamine transporter type 2 (VMAT2) (K i ≈ 100 nM), resulting in decreased uptake of monoamines into synaptic vesicles and depletion of monoamine stores." ([DailyMed: Xenazine (tetrabenazine) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac768bab-8afa-4446-bc7f-caeeffec0cda), versión del 2026-11-06; consultado el 2026-11-19). Según el conocimiento farmacológico general, la tetrabenazina es un inhibidor reversible de VMAT2 que agota las monoaminas presinápticas (dopamina, serotonina, noradrenalina). Los datos de farmacología también registran su unión a VMAT1 (SLC18A1) y VMAT2 (SLC18A2).

**Honestamente, no se identifica un vínculo mecanístico plausible.** La enfermedad renal poliquística y la enfermedad hepática poliquística se asocian con genes ciliares y del retículo endoplásmico (por ejemplo, GANAB), sin relación conocida con el transporte de monoaminas. El puntaje alto (0.9990) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no está respaldado por ensayos ni literatura. La similitud con la indicación original (trastornos del movimiento) no ha sido evaluada.

Las otras predicciones del modelo (displasia renal-hepática-pancreática, síndrome de Joubert con defecto renal, nefritis intersticial cariomegálica, porfiria aguda intermitente, entre otras) presentan el mismo patrón: puntajes altos, sin evidencia clínica y sin conexión mecanística conocida.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal predicha.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20034891 | TETMODIS | TABLETA | TETRABENAZINA | Vigente |
| 20203198 | TETRABEX® | TABLETA RECUBIERTA | TETRABENAZINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124-tetrabenazine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ningún registro se encuentra vigente actualmente." Eliminado: afirmaba que ningún registro sanitario está vigente, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23), donde los registros del medicamento figuran como vigentes. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124-tetrabenazine-1 -->

---

<!-- review:begin co-lf-20261225-tetrabenazine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tetrabenazine los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | AXON PHARMA S.A.S. | 1 |
| Titular del registro | BIOS PHARMED GROUP SAS | 1 |
| Descripción ATC | TETRABENAZINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tetrabenazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo según el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): enfermedad de Parkinson y trastornos parkinsonianos, síndrome de QT largo (incluida la forma familiar) y torsades de pointes, hipotensión ortostática e hipotensión, atrofia multisistémica, síndrome de taquicardia postural ortostática, trastornos de ansiedad, trastorno neurótico, trastorno distímico, enfermedad hepática, enfermedad de la vesícula biliar, acatisia inducida por fármacos, discinesia tardía y discinesia linguo-facio-bucal, e hiperprolactinemia (incluidas formas familiar, adquirida y por tumor hipofisario productor de prolactina).
- **Interacciones farmacológicas**: no se identificaron interacciones fármaco-fármaco con nivel de gravedad; solo se registró la actividad sobre los transportadores VMAT1 y VMAT2.
- Para advertencias y contraindicaciones oficiales, consultar el prospecto.
- Para la porfiria aguda intermitente, el metabolismo hepático de la tetrabenazina (CYP2D6) y su seguridad en esa condición no están caracterizados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en un puntaje del modelo, sin ensayos clínicos, sin literatura y sin vínculo mecanístico plausible. Además, el perfil de seguridad incluye numerosas condiciones de riesgo, incluidas hepáticas.

<!-- review:begin co-lic-20261105-tetrabenazine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los dos registros sanitarios en Colombia están cancelados y el perfil de seguridad incluye numerosas condiciones de riesgo, incluidas hepáticas." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tetrabenazine-2 -->

**Para avanzar se necesita:**
- Obtener datos del mecanismo de acción y evaluar si existe alguna hipótesis biológica que conecte VMAT2 con la patogenia de la enfermedad renal poliquística.
- Estudios preclínicos que respalden la hipótesis.
- Obtener y revisar el prospecto oficial (advertencias y contraindicaciones) del INVIMA.
- Revisión de seguridad hepática y cardiaca (QT) antes de considerar cualquier uso en poblaciones con enfermedad renal o hepática.

<!-- review:begin co-lic-20261031-tetrabenazine-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria (registros cancelados) y la disponibilidad real del producto en Colombia. / Revisión de seguridad hepática y cardiaca (QT) antes de considerar cualquier uso en poblaciones con enfermedad renal o hepática." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-tetrabenazine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registros cancelados) y la disponibilidad real del producto en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "los dos registros sanitarios en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xenazine (tetrabenazine) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac768bab-8afa-4446-bc7f-caeeffec0cda) |
| 2026-11-24 | Eliminado: afirmaba que ningún registro sanitario está vigente | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

