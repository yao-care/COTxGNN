---
layout: default
title: Tetrabenazina
parent: Solo Predicción del Modelo (L5)
nav_order: 808
evidence_level: L5
indication_count: 10
drugbank_id: DB04844
monitor_inn: "Tetrabenazine"
predicted_indications: ["polycystic kidney disease 3 with or without polycystic liver disease", "renal-hepatic-pancreatic dysplasia", "Joubert syndrome with renal defect", "karyomegalic interstitial nephritis", "thoracic malformation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "acute intermittent porphyria", "adult familial nephronophthisis-spastic quadriparesia syndrome", "atypical glycine encephalopathy", "congenital disorder of glycosylation with defective fucosylation"]
last_modified_at: 2026-12-22
description: "Tetrabenazina: nueva indicación predicha, Polycystic kidney disease 3 with or without polycystic liver disease (nivel de evidencia L5). Indicación original: TETRABENAZINA"
---

# Tetrabenazina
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

## Tetrabenazina: Polycystic kidney disease 3 with or without polycystic liver disease
{: .text-alpha }

## Resumen en Una Frase

Tetrabenazina es un fármaco de administración oral que se comercializa actualmente en Colombia.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal poliquística tipo 3 con o sin enfermedad hepática poliquística (polycystic kidney disease 3 with or without polycystic liver disease)**,
pero hasta ahora **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TETRABENAZINA |
| Nueva Indicación Predicha | Polycystic kidney disease 3 with or without polycystic liver disease |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tetrabenazina (traducción no oficial): «Se desconoce el mecanismo preciso por el cual XENAZINE (tetrabenazina) ejerce sus efectos antikoreicos, pero se cree que está relacionado con su efecto como agente depletor reversible de monoaminas (como dopamina, serotonina, norepinefrina e histamina) de las terminaciones nerviosas. La tetrabenazina inhibe de forma reversible el transportador vesicular de monoaminas humano tipo 2 (VMAT2) (K i ≈ 100 nM), lo que da lugar a una disminución de la captación de monoaminas en las vesículas sinápticas y a la depleción de los depósitos de monoaminas.» Texto original en inglés: "The precise mechanism by which XENAZINE (tetrabenazine) exerts its anti-chorea effects is unknown but is believed to be related to its effect as a reversible depletor of monoamines (such as dopamine, serotonin, norepinephrine, and histamine) from nerve terminals. Tetrabenazine reversibly inhibits the human vesicular monoamine transporter type 2 (VMAT2) (K i ≈ 100 nM), resulting in decreased uptake of monoamines into synaptic vesicles and depletion of monoamine stores." ([DailyMed: Xenazine (tetrabenazine) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac768bab-8afa-4446-bc7f-caeeffec0cda), versión del 2026-11-06; consultado el 2026-12-21). Según la información conocida, la tetrabenazina es un inhibidor reversible de VMAT2 que reduce los depósitos de monoaminas en las terminales presinápticas.

No se identifica un vínculo mecanístico plausible entre ese efecto y la formación de quistes renales o la patología asociada a las ciliopatías. La enfermedad predicha tiene un origen genético y estructural distinto al de los trastornos del movimiento, que es donde se usa clásicamente este mecanismo.

Por lo tanto, el puntaje elevado (0.9990) debe interpretarse únicamente como una salida computacional sin validación. No hay estudios que sustenten una aplicabilidad real, y cualquier conexión sigue siendo especulativa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación predicha.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20034891 | TETMODIS | TABLETA | TETRABENAZINA | Vigente |
| 20203198 | TETRABEX® | TABLETA RECUBIERTA | TETRABENAZINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos, literatura ni un mecanismo plausible que la respalde, por lo que el nivel de evidencia es L5. El puntaje del modelo por sí solo no justifica avanzar.

**Para avanzar se necesita:**
- Obtener datos del mecanismo de acción de la tetrabenazina y analizar si existe algún vínculo biológico con la enfermedad predicha.
- Revisar el prospecto aprobado por INVIMA para conocer advertencias y contraindicaciones, ya que no se dispone de información de seguridad.
- Realizar estudios preclínicos o una revisión de literatura específica que evalúe esta enfermedad antes de considerar cualquier estudio clínico.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xenazine (tetrabenazine) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac768bab-8afa-4446-bc7f-caeeffec0cda) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Xenazine (tetrabenazine) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac768bab-8afa-4446-bc7f-caeeffec0cda) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

