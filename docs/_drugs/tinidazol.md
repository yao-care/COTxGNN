---
layout: default
title: Tinidazol
parent: Solo Predicción del Modelo (L5)
nav_order: 817
evidence_level: L5
indication_count: 10
drugbank_id: DB00911
monitor_inn: "Tinidazole"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "breast fibrocystic disease", "AIDS", "apocrine adenosis of breast", "blunt duct adenosis of breast", "AIDS related complex", "congenital human immunodeficiency virus", "benign mammary dysplasia"]
last_modified_at: 2026-12-22
description: "Tinidazol: nueva indicación predicha, Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) (nivel de evidencia L5). Indicación original: TINIDAZOL"
---

# Tinidazol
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

## Tinidazol: Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis)
{: .text-alpha }

## Resumen en Una Frase

Tinidazol es un antimicrobiano de la familia de los 5-nitroimidazoles, activo contra bacterias anaerobias y protozoos.
El modelo TxGNN predice que podría ser útil para **vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis)**.
Hasta ahora no hay **ensayos clínicos ni publicaciones** que estudien directamente esta indicación, por lo que se trata de una predicción sin respaldo clínico.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TINIDAZOL |
| Nueva Indicación Predicha | Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 13 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 13) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tinidazol (traducción no oficial): «El tinidazol es un agente antiprotozoario y antibacteriano. […] El tinidazol es un agente antiprotozoario y antibacteriano. El grupo nitro del tinidazol es reducido por extractos celulares de Trichomonas. El radical nitro libre generado como resultado de esta reducción puede ser responsable de la actividad antiprotozoaria.» Texto original en inglés: "Tinidazole is an antiprotozoal, antibacterial agent.. […] Tinidazole is an antiprotozoal, antibacterial agent. The nitro- group of tinidazole is reduced by cell extracts of Trichomonas. The free nitro- radical generated as a result of this reduction may be responsible for the antiprotozoal activity." ([DailyMed: Tindamax (tinidazole) prescribing information, Mission Pharmacal Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0d01539-8413-4703-94cc-d221918630a1), versión del 2026-12-02; consultado el 2026-12-21). Según la información conocida, tinidazol pertenece a los 5-nitroimidazoles. Esta clase actúa contra anaerobios y protozoos, y su eficacia antimicrobiana está bien establecida.

La vaginitis atrófica posmenopáusica se debe principalmente a la deficiencia de estrógenos, no a una infección. Por eso el vínculo mecanístico directo es débil. Un posible beneficio se limitaría a tratar una infección vaginal concomitante, como vaginosis bacteriana o tricomoniasis. Ese uso ya corresponde a la actividad antimicrobiana habitual del fármaco y no constituye una señal de reposicionamiento.

El puntaje del modelo es muy alto (0,9993), pero no hay estudios que lo respalden. Debe interpretarse como una hipótesis para explorar y no como evidencia de eficacia. Una evaluación seria requeriría definir primero si existe un componente infeccioso que justifique el uso.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en Colombia

Hay registros sanitarios vigentes para tinidazol en Colombia (13 en total), en tabletas y suspensión oral. Se muestran cinco de ellos como ejemplo:

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980027 | TINIDAZOL 500 MG | TABLETA CUBIERTA CON PELICULA | TINIDAZOL | Vigente |
| 19961239 | ZOLTIFAR ®500 MG | TABLETA RECUBIERTA | TINIDAZOL | Vigente |
| 19961241 | TINIDAZOL 500 MG TABLETA RECUBIERTA | TABLETA | TINIDAZOL | Vigente |
| 19973784 | MEMBITROL SUSPENSION | SUSPENSION ORAL | TINIDAZOL | Vigente |
| 19987527 | MEMBITROL®1 G TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | TINIDAZOL | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados no se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien directamente esta enfermedad (nivel L5). Además, la causa principal de la vaginitis atrófica es hormonal y no infecciosa, así que el vínculo mecanístico es débil.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco.
- Información de seguridad del prospecto (advertencias y contraindicaciones).
- Revisión de la literatura para determinar si existe algún subgrupo con componente infeccioso en el que tinidazol aporte beneficio.
- Un estudio exploratorio, si la revisión lo justifica, que compare tinidazol con el tratamiento estándar (estrógenos locales) en esta población.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tindamax (tinidazole) prescribing information, Mission Pharmacal Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0d01539-8413-4703-94cc-d221918630a1) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

