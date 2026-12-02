# Ranuk Orbit — Alcance, tareas pendientes y fechas (propuesta)

> Este documento fue generado por Ranukita siguiendo el paso definido por Emilio en Notion: "Completar detalles faltantes (definir alcance, tareas pendientes y fechas)."
> Las fechas están marcadas como **propuesta** para que Emilio las confirme.

---

## Alcance del proyecto

Ranuk Orbit es la plataforma web profesional de Emilio Ranucoli para portfolio de fotografía de viajes, drones y contenido POV (Ray-Ban Meta). Está en estado **Beta avanzado**: todas las funcionalidades técnicas están implementadas.

### ✅ Alcance incluido (ya implementado en `main`)
- Landing page principal responsive
- Sistema de optimización de imágenes (WebP, AVIF)
- Sistema de optimización de videos (H.264, AV1)
- PWA completa (manifest + service worker)
- Despliegue en Cloudflare Pages / Vercel, dominio `ranukorbit.com` (comprado)
- SSL automático
- SEO completo (meta tags, sitemap, robots.txt)
- Google Analytics + Cloudflare Analytics
- Formulario de contacto (Formspree) con validación
- Sistema de newsletter integrado
- Performance: lazy loading, CDN, caché y actualizaciones automáticas
- Integración con redes sociales

### ❌ Alcance excluido (fase 2 / futuro)
- i18n completo (traducciones)
- Blog / sistema de noticias
- Sistema de comentarios
- Búsqueda interna

---

## Tareas pendientes (verificadas con su archivo)

### P1 — Real testimonials (bloqueador de lanzamiento)
**Archivo:** `ranuk-data.js` (array `TESTIMONIALS_V2`)
**Estado:** Bloqueado en contenido, no en código.
**Qué falta:** Reemplazar placeholders (amigos/familia) por testimonios reales de clientes pagos o barter (DJI, turismo, hoteles, aerolíneas, agencias). Cada entrada necesita `name`, `role` (en/es/it), `quote` (en/es/it) y `logo` (`/media/optimized/brands/<marca>.svg`).
**Evidencia:** `PENDING.md` detalla el formato exacto y advierte no publicar testimonios genéricos ("Emi es increíble").

### P3 — Press / PR section (incompleto)
**Archivo:** `ranuk-data.js` (array `PRESS_V2`) + sección de prensa en la web
**Estado:** Incompleto.
**Qué falta:** Agregar material de prensa real (logos y enlaces a artículos/medios) y crear la sección de prensa funcional.

### P2 — Landing pages per location (SEO)
**Archivo:** rutas `/en/places/<ubicacion>/` (ej. `/en/places/sardinia/`)
**Estado:** Alcanzado, no iniciado.
**Qué falta:** Página dedicada por ubicación con héroe propio, grilla completa de archivos de ese lugar y texto único (no reciclado del bio principal).

---

## Fechas propuestas (para confirmar por Emilio)

| Versión | Alcance | Fecha propuesta |
|---------|---------|-----------------|
| 1.0 (Beta) | Lanzamiento beta (técnico listo) | 2026-08-06 (ya cumplida) |
| 1.1 | Testimonios reales + Press/PR | 2026-12-15 |
| 1.2 | Landing pages por ubicación (SEO) | 2026-09-15 (revisar) |
| 1.3 | i18n, blog, comentarios, búsqueda | Por definir (fase 2) |

---

**Siguiente acción:** Emilio confirma las fechas y, si tiene material de testimonios/prensa real, se pasa a editar `ranuk-data.js`.
