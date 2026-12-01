---
layout: default
title: Enoxaparin
parent: Solo Predicción del Modelo (L5)
nav_order: 252
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Enoxaparin: nueva indicación predicha, Trombofilia por deficiencia de proteína C, autosómica recesiva (nivel de evidencia L5). Indicación original: ENOXAPARINA"
monitor_inn: "enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
---

# Enoxaparin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Enoxaparina: Trombofilia por deficiencia de proteína C, autosómica recesiva
{: .text-alpha }

## Resumen en Una Frase

Enoxaparina es una heparina de bajo peso molecular (anticoagulante) que en Colombia figura en sus registros sanitarios solo con el nombre del principio activo, sin una indicación detallada.
El modelo TxGNN predice que podría ser efectivo para **trombofilia por deficiencia de proteína C, autosómica recesiva**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ENOXAPARINA (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Trombofilia por deficiencia de proteína C, autosómica recesiva |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 10 de 15) |
| Número de Registros Sanitarios | 15 (vigentes: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Enoxaparin (traducción no oficial): «La enoxaparina es una heparina de bajo peso molecular con propiedades antitrombóticas.» Texto original en inglés: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), versión del 2026-05-28; consultado el 2026-11-19). Según el conocimiento general, la enoxaparina es una heparina de bajo peso molecular que potencia la acción de la antitrombina III e inhibe principalmente el factor Xa y, en menor grado, la trombina. Su eficacia como anticoagulante está bien establecida, aunque los registros colombianos no detallan la indicación aprobada.

En la deficiencia de proteína C se pierde la inactivación de los factores Va y VIIIa mediada por la proteína C activada, lo que genera un estado protrombótico. Por ello existe una lógica mecanística para usar un anticoagulante: la enoxaparina bloquea la cascada de coagulación por una vía distinta a la que está deficiente.

Esta justificación es plausible, pero se apoya en biología general de la anticoagulación. En las formas graves autosómicas recesivas (por ejemplo, la púrpura fulminante neonatal) el manejo habitual combina concentrado de proteína C y anticoagulación, y las heparinas se usan como parte del tratamiento. Los datos disponibles no permiten verificar ni graduar este uso. También es relevante el puente con heparina al iniciar antagonistas de la vitamina K, que en estos pacientes pueden causar necrosis cutánea por warfarina. El puntaje alto de TxGNN es solo una predicción computacional.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-enoxaparin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros están cancelados, por lo que actualmente no hay productos vigentes con estos registros." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-enoxaparin-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19950452 | CLENOX ® | SOLUCION INYECTABLE | ENOXAPARINA | Vigente |
| 20007986 | ENOXALOW® | SOLUCION INYECTABLE | ENOXAPARINA | Vigente |
| 20084687 | ENOXAPARINA SODICA JERINGAS PRELLENADAS 60 MG/ 0.6 ML | SOLUCION INYECTABLE | ENOXAPARINA | Vigente |
| 36240 | CLEXANE INYECTABLE 20 MG / 0.2 ML. | SOLUCION INYECTABLE | ENOXAPARINA | Vigente |
| 36241 | CLEXANE 40 MG/ 0.4 ML INYECTABLE. | SOLUCION INYECTABLE | ENOXAPARINA | Vigente |

Se muestran 5 de 15 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento TxGNN (PrimeKG) asocia la enoxaparina con contraindicación en las siguientes condiciones:
  - Hemorragia y trastornos de la coagulación: hemorragia intracraneal e intracerebral, enfermedad de la coagulación sanguínea, hemofilia, trombocitopenia, trombocitopenia inducida por heparina, trombastenia de Glanzmann, defecto cualitativo de plaquetas, deficiencia de antitrombina III, desprendimiento prematuro de placenta, enfermedad hematológica.
  - Hepáticas y biliares: insuficiencia hepática, enfermedad de las vías biliares, ictericia obstructiva.
  - Digestivas: úlcera péptica activa, colitis ulcerosa, enfermedad inflamatoria intestinal.
  - Cardiovasculares e infecciosas: endocarditis infecciosa (incluida la endocarditis bacteriana subaguda), arteriosclerosis obliterante.
  - Oculares: enfermedad de la retina, retinitis, retinopatía diabética, retinopatía hipertensiva, catarata diabética.
  - Óseas: osteoporosis y osteoporosis posmenopáusica.
- **Interacciones farmacológicas:** se identificaron 174 interacciones en total. Entre las de nivel **mayor** destacan:
  - Antiagregantes y antiinflamatorios: ácido acetilsalicílico, ibuprofeno, ketorolaco, abciximab.
  - Trombolíticos: alteplasa.
  - Oncológicos: acalabrutinib, trastuzumab emtansina, ibritumomab tiuxetán, tositumomab (incluido tositumomab I-131).
  - Otros: deferasirox.

  Entre las de nivel **moderado** figuran dexfenfluramina, fenfluramina, sibutramina, yoduro I-131, yoduro I-123, sugammadex, aliskiren, diclofenaco tópico y ketorolaco oftálmico.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5) y en un razonamiento mecanístico general, sin ensayos ni literatura para este par fármaco-enfermedad.

<!-- review:begin co-lic-20261105-enoxaparin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya únicamente en el modelo (nivel L5) y en un razonamiento mecanístico general, sin ensayos ni literatura para este par fármaco-enfermedad. Además, los dos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-enoxaparin-2 -->

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre heparinas de bajo peso molecular en deficiencia de proteína C (casos, series y guías).
- Datos del mecanismo de acción desde DrugBank.
- Descarga y análisis del prospecto de INVIMA para advertencias y contraindicaciones oficiales.
- Verificar la disponibilidad actual de enoxaparina en Colombia con registros vigentes.
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original.
- Revisión de seguridad específica para pacientes pediátricos y neonatos, dado el perfil de la forma autosómica recesiva grave.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros están cancelados, por lo que actualmente no hay productos vigentes con estos registros" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

