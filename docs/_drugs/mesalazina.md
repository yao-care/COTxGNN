---
layout: default
title: Mesalazina
parent: Solo Predicción del Modelo (L5)
nav_order: 553
evidence_level: L5
indication_count: 6
drugbank_id: DB00244
monitor_inn: "Mesalazine"
predicted_indications: ["congenital hypotrichosis with juvenile macular dystrophy", "osteoarthritis", "rheumatoid arthritis", "seborrheic keratosis", "vulvar inverted follicular keratosis", "pseudoachondroplasia"]
last_modified_at: 2026-12-22
description: "Mesalazina: nueva indicación predicha, hipotricosis congénita con distrofia macular juvenil (congenital hypotrichosis with juvenile macular dystrophy) (nivel de evidencia L5)."
---

# Mesalazina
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

## Mesalazina: hipotricosis congénita con distrofia macular juvenil (congenital hypotrichosis with juvenile macular dystrophy)
{: .text-alpha }

## Resumen en Una Frase

Mesalazina es un antiinflamatorio del grupo de los aminosalicilatos (5-ASA) con múltiples registros sanitarios en Colombia.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis congénita con distrofia macular juvenil (congenital hypotrichosis with juvenile macular dystrophy)**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MESALAZINA |
| Nueva Indicación Predicha | hipotricosis congénita con distrofia macular juvenil (congenital hypotrichosis with juvenile macular dystrophy) |
| Puntaje de Predicción TxGNN | 0.9965 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 13) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mesalazina (traducción no oficial): «El mecanismo de acción de la mesalamina (5-ASA) no se comprende por completo, pero parece ser un efecto antiinflamatorio local sobre las células epiteliales del colon. La producción mucosa de metabolitos del ácido araquidónico, tanto a través de las vías de la ciclooxigenasa, es decir, prostanoides, como a través de las vías de la lipoxigenasa, es decir, leucotrienos y ácidos hidroxieicosatetraenoicos, está aumentada en pacientes con colitis ulcerosa, y es posible que el 5-ASA disminuya la inflamación al bloquear la producción de metabolitos del ácido araquidónico.» Texto original en inglés: "The mechanism of action of mesalamine (5-ASA) is not fully understood, but appears to be a local anti-inflammatory effect on colonic epithelial cells. Mucosal production of arachidonic acid metabolites, both through the cyclooxygenase pathways, i.e., prostanoids, and through the lipoxygenase pathways, i.e., leukotrienes and hydroxyeicosatetraenoic acids, is increased in patients with ulcerative colitis, and it is possible that 5-ASA diminishes inflammation by blocking production of arachidonic acid metabolites." ([DailyMed: Apriso (mesalamine) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7951139c-b271-45a4-b523-34b23800917b), versión del 2026-12-07; consultado el 2026-12-21). Según la información conocida, la mesalazina actúa principalmente mediante mecanismos antiinflamatorios: activación de PPAR-gamma, inhibición de ciclooxigenasa y lipoxigenasa, y modulación de NF-kB.

La hipotricosis congénita con distrofia macular juvenil es un trastorno genético raro, causado por mutaciones en CDH3 que afectan la adhesión celular. Los mecanismos antiinflamatorios de la mesalazina no corrigen este defecto de base, por lo que **no se identifica un vínculo mecanístico creíble**.

El puntaje elevado del modelo es solo una predicción computacional. No tiene respaldo de ensayos ni de literatura, por lo que debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Se listan hasta 5 registros sanitarios; la lista de registros es parcial (se registran al menos 20).

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19978379 | SALOFALK® 1000 MG | GRANULOS | MESALAZINA | Vigente |
| 19979281 | PENTASA 500 MG | TABLETA DE LIBERACION PROLONGADA | MESALAZINA | Vigente |
| 19982968 | PENTASA®1 G GRANULOS DE LIBERACION PROLONGADA | GRANULOS | MESALAZINA | Vigente |
| 19995433 | PENTASA® SUPOSITORIOS | SUPOSITORIO | MESALAZINA | Vigente |
| 19998498 | MESAX4G / 60 ML SUSPENSION RECTAL | SUSPENSION PARA ADMINISTRAR POR VIA RECTAL | MESALAZINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura, y no existe un vínculo mecanístico creíble entre la acción antiinflamatoria de la mesalazina y un defecto de adhesión celular de origen genético (CDH3). El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco obtenidos de fuentes de referencia
- Información de seguridad del prospecto aprobado por INVIMA (advertencias y contraindicaciones)
- Evidencia preclínica que justifique una hipótesis biológica para esta enfermedad
- Revisar si otras predicciones del modelo cuentan con mejor sustento antes de invertir en esta línea

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Apriso (mesalamine) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7951139c-b271-45a4-b523-34b23800917b) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

