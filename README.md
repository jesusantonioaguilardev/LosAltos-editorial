# Los Altos — sitio con diseño editorial

Sitio de una sola página para Los Altos, Clínica de Salud Mental y Adicciones (Hermosillo, Sonora).

- `index.html`: contenido (portada, servicios, lo que atendemos, equipo con filtros, filosofía, instalaciones y contacto).
- `estilos.css`: diseño con una sola tipografía (DM Sans) y los colores del logo.
- `sitio.js`: menú en celular, reloj de Hermosillo, filtros del equipo, botón de WhatsApp y aparición de secciones.
- `idioma.js`: versión en inglés (selector ES / EN; con `?lang=en` abre en inglés). Las traducciones están al inicio del archivo.
- `img/` y `pdf/`: fotos y el folleto.

## SEO y vista previa al compartir

`generar-seo.py` llena el bloque `<!-- SEO -->` de `index.html` (canonical, Open Graph, Twitter y datos estructurados de la clínica y del centro médico) y genera:

- Páginas enlazables `residencial/`, `centro-medico/` y `emt/`, copiadas de las secciones de `index.html`.
- Imágenes de vista previa para WhatsApp y redes (`img/og-*.jpg`, 1200×630).
- `sitemap.xml` y `robots.txt`.

Después de editar `index.html`, o al pasar a un dominio propio (cambia `SITIO` dentro del script), corre:

```bash
python generar-seo.py
```

No edites a mano `residencial/`, `centro-medico/` ni `emt/`: se sobrescriben.

## Ver en local

```bash
python -m http.server 8000
```
