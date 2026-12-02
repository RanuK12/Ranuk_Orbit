# Ranuk Orbit — Detalles Faltantes: Alcance, Tareas y Fechas

> Fuente: paso definido por Emilio en Notion (proyecto Ranuk Orbit). Fecha: 2026-12-02.

---

## 1. Alcance del proyecto (consolidado)

**Producto:** Plataforma web profesional (portfolio) de Emilio Ranucoli enfocada en fotografía de viajes, drones y contenido POV para Ray-Ban Meta.

**Dominio:** ranukorbit.com (ya comprado)

**Hosting:** Cloudflare Pages (despliegue automático) + SSL automático

**Stack:** HTML/CSS/JS estático, PWA (manifest + service worker), optimización de imágenes (WebP, AVIF) y video (H.264, AV1), Google Analytics + Cloudflare Analytics, SEO completo (meta tags, sitemap, robots.txt), formulario de contacto con validación, sistema de newsletter integrado, lazy loading, CDN.

**Fase 1 (incluida, en curso):**
- Landing page principal responsive
- Optimización de imágenes y videos
- PWA completa
- Despliegue automático en Cloudflare Pages
- SEO y analítica
- Formulario de contacto y newsletter
- Integración con redes sociales

**Fase 2 (excluida, pendiente):**
- i18n / traducción completa
- Blog / sistema de noticias
- Sistema de comentarios
- Búsqueda interna
- Landing pages por ubicación (SEO local)

---

## 2. Tareas pendientes (con fechas)

| # | Tarea | Origen | Estado | Fecha límite | Responsable |
|---|-------|--------|--------|--------------|-------------|
| 1 | Merge rama `orbit-hero-video-60fps` (hero video 60fps H.264) | HANDOFF | Pendiente | 2026-12-04 | Ranuk IT |
| 2 | Merge rama `orbit-seo-meta-localization` (SEO meta + localización base) | HANDOFF | Pendiente | 2026-12-04 | Ranuk IT |
| 3 | Merge rama `orbit-nav-cinematic` (nav cinemática) | HANDOFF | Pendiente | 2026-12-05 | Ranuk IT |
| 4 | Merge rama `orbit-globe-marker-normal` (globo + marcadores) | HANDOFF | Pendiente | 2026-12-05 | Ranuk IT |
| 5 | Revisar y aplicar fixes de `vercel.json` | HANDOFF | Pendiente | 2026-12-05 | Ranuk IT |
| 6 | Checklist final: PWA, SSL, analytics, formulario contacto, newsletter | HANDOFF | Pendiente | 2026-12-07 | Ranuk IT |
| 7 | Despliegue a producción en Cloudflare Pages (ranukorbit.com) | HANDOFF | Pendiente | 2026-12-08 | Ranuk IT |
| 8 | Definir contenido real: testimonios, material de prensa, fotos/videos de Emilio | alcance_proyecto.md (restricción) | Pendiente | 2026-12-10 | Emilio |

**Criterio de "hecho":** sitio en producción en ranukorbit.com, PWA instalable, SEO activo, formulario y newsletter funcionales, analytics midiendo.

---

## 3. Hitos y fechas clave

| Hito | Fecha | Entregable |
|------|-------|------------|
| Hito 1 — Features mergeadas a main | 2026-12-05 | 4 ramas de features + vercel.json en main |
| Hito 2 — Checklist final aprobado | 2026-12-07 | PWA, SSL, analytics, contacto, newsletter verificados |
| Hito 3 — Producción en vivo | 2026-12-08 | ranukorbit.com desplegado en Cloudflare Pages |
| Hito 4 — Contenido real cargado | 2026-12-10 | Testimonios, prensa, fotos y videos de Emilio en el sitio |

---

## 4. Próximo paso inmediato

Mergear las 4 ramas de features pendientes (listadas en HANDOFF.md) a `main`, empezando por `orbit-hero-video-60fps`, en branch `ranukita/086421`.
