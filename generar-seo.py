"""Genera el SEO del sitio de Los Altos.

Qué hace:
  - Llena el bloque <!-- SEO --> de index.html (canonical, Open Graph, Twitter y datos estructurados).
  - Crea las páginas enlazables residencial/, centro-medico/ y emt/ a partir de las secciones de index.html.
  - Crea las imágenes de vista previa (img/og-*.jpg), sitemap.xml y robots.txt.

Cuándo correrlo: después de editar index.html o al cambiar de dominio.
    python generar-seo.py

Al publicar en el dominio propio, cambia SITIO y vuelve a correrlo.
"""
import json
import re
from datetime import date
from pathlib import Path

SITIO = "https://jesusantonioaguilardev.github.io/LosAltos-editorial/"
NOMBRE = "Clínica Los Altos"
RAIZ = Path(__file__).resolve().parent
INDEX = RAIZ / "index.html"

PAGINAS = [
    {
        "ruta": "",
        "titulo": "Los Altos | Clínica de salud mental y adicciones en Hermosillo",
        "descripcion": "Primera clínica hospitalaria privada de Sonora dedicada a la salud mental y adicciones. Psiquiatría, rehabilitación residencial, neuropsicología y atención 24/7.",
        "foto": "fachada.webp",
        "og": "og-inicio.jpg",
    },
    {
        "ruta": "residencial/",
        "titulo": "Tratamiento residencial para adicciones y salud mental en Hermosillo | Los Altos",
        "descripcion": "Programa residencial intensivo con psiquiatría, psicología y medicina: estabilización, terapia cognitivo-conductual y DBT, trabajo con la familia y plan de egreso. Mesa del Seri, Hermosillo.",
        "foto": "habitacion.webp",
        "og": "og-residencial.jpg",
        "secciones": ["residencial", "contacto"],
        "miga": "Tratamiento residencial",
    },
    {
        "ruta": "centro-medico/",
        "titulo": "Centro Médico Avanzado en Hermosillo: psiquiatría y psicología | Los Altos",
        "descripcion": "Tratamientos ambulatorios con más de 12 especialistas: psicología, psiquiatría, nutrición, fisioterapia y neuroestimulación. Calle Gral. José María Yáñez 21, San Benito, Hermosillo.",
        "foto": "yanez-fachada.webp",
        "og": "og-centro-medico.jpg",
        "secciones": ["centro-medico", "contacto"],
        "miga": "Centro Médico Avanzado",
    },
    {
        "ruta": "emt/",
        "titulo": "Estimulación magnética transcraneal (EMT / TMS) en Hermosillo | Los Altos",
        "descripcion": "Tratamiento ambulatorio y no invasivo de estimulación magnética transcraneal en el Centro Médico Avanzado de Clínica Los Altos, Hermosillo. Valoración previa y folleto descargable.",
        "foto": "serv-emt.webp",
        "og": "og-emt.jpg",
        "secciones": ["emt", "contacto"],
        "miga": "Estimulación magnética transcraneal",
    },
]

ORGANIZACION = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "MedicalOrganization",
            "@id": SITIO + "#organizacion",
            "name": "Los Altos Clínica de Salud Mental y Adicciones",
            "alternateName": NOMBRE,
            "url": SITIO,
            "logo": SITIO + "img/logo.svg",
            "email": "admon.clinicalosaltos@gmail.com",
            "telephone": "+52 662 138 7801",
            "medicalSpecialty": ["Psychiatric", "Neurologic"],
            "sameAs": [
                "https://www.instagram.com/losaltosclinica/",
                "https://www.facebook.com/ClinicaLosAltosMX",
            ],
        },
        {
            "@type": "MedicalClinic",
            "@id": SITIO + "#clinica",
            "name": "Clínica Los Altos",
            "description": "Clínica residencial de salud mental y adicciones. Internamientos y urgencias 24/7.",
            "url": SITIO,
            "image": SITIO + "img/og-inicio.jpg",
            "telephone": "+52 662 138 7801",
            "parentOrganization": {"@id": SITIO + "#organizacion"},
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Calle Palo Alto s/n, localidad Mesa del Seri",
                "addressLocality": "Hermosillo",
                "addressRegion": "Sonora",
                "addressCountry": "MX",
            },
            "openingHoursSpecification": {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                "opens": "00:00",
                "closes": "23:59",
            },
        },
        {
            "@type": "MedicalClinic",
            "@id": SITIO + "#centro-medico",
            "name": "Los Altos Centro Médico Avanzado",
            "description": "Tratamientos ambulatorios: psicología, psiquiatría, nutrición, fisioterapia y neuroestimulación.",
            "url": SITIO + "centro-medico/",
            "image": SITIO + "img/og-centro-medico.jpg",
            "telephone": "+52 662 380 0030",
            "parentOrganization": {"@id": SITIO + "#organizacion"},
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Calle Gral. José María Yáñez 21, San Benito",
                "postalCode": "83190",
                "addressLocality": "Hermosillo",
                "addressRegion": "Sonora",
                "addressCountry": "MX",
            },
            "geo": {"@type": "GeoCoordinates", "latitude": 29.0918354, "longitude": -110.957995},
            "hasMap": "https://www.google.com/maps/place/Los+Altos+Centro+M%C3%A9dico/@29.0918354,-110.957995,17z",
            "openingHoursSpecification": [
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                    "opens": "08:00",
                    "closes": "20:00",
                },
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": "Saturday",
                    "opens": "08:00",
                    "closes": "17:00",
                },
            ],
        },
    ],
}


def esc(texto):
    return texto.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def bloque_seo(p, extra_jsonld=None):
    url = SITIO + p["ruta"]
    imagen = SITIO + "img/" + p["og"]
    lineas = [
        "<!-- SEO -->",
        f'<link rel="canonical" href="{url}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="es_MX">',
        f'<meta property="og:site_name" content="{NOMBRE}">',
        f'<meta property="og:title" content="{esc(p["titulo"])}">',
        f'<meta property="og:description" content="{esc(p["descripcion"])}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{imagen}">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(NOMBRE)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(p["titulo"])}">',
        f'<meta name="twitter:description" content="{esc(p["descripcion"])}">',
        f'<meta name="twitter:image" content="{imagen}">',
    ]
    for datos in [ORGANIZACION if not extra_jsonld else None, extra_jsonld]:
        if datos:
            lineas.append('<script type="application/ld+json">' + json.dumps(datos, ensure_ascii=False) + "</script>")
    lineas.append("<!-- /SEO -->")
    return "\n  ".join(lineas)


def imagen_og(origen, destino):
    from PIL import Image

    im = Image.open(RAIZ / "img" / origen).convert("RGB")
    ancho, alto = 1200, 630
    escala = max(ancho / im.width, alto / im.height)
    im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    x, y = (im.width - ancho) // 2, (im.height - alto) // 2
    im.crop((x, y, x + ancho, y + alto)).save(RAIZ / "img" / destino, "JPEG", quality=82, optimize=True, progressive=True)


def seccion(html, ident):
    m = re.search(rf'<section class="[^"]*" id="{ident}">.*?</section>', html, re.S)
    if not m:
        raise SystemExit(f"No encontré la sección #{ident} en index.html")
    return m.group(0)


def seccion_emt(html):
    m = re.search(r'<li class="aparece"><div class="serv-cabeza"><h3>(Estimulación magnética transcraneal[^<]*)</h3>(<img[^>]*>)</div><div>(.*?)</div></li>', html, re.S)
    if not m:
        raise SystemExit("No encontré el servicio de EMT en index.html")
    titulo, foto, cuerpo = m.groups()
    cuerpo = re.sub(r'<p><a class="enlace-folleto" href="emt/">.*?</a></p>', "", cuerpo)
    foto = foto.replace('loading="lazy"', 'fetchpriority="high"')
    return (
        '<section class="seccion centro" id="emt">\n      <div class="contenedor">\n        <div class="centro-grid">\n'
        f'          <div class="aparece">\n            <h2 class="titular">{titulo}</h2>\n'
        '            <p class="subtitulo-centro">Tratamiento ambulatorio en el Centro Médico Avanzado</p>\n'
        f"            {cuerpo}\n"
        '            <p class="direccion-centro">Calle Gral. José María Yáñez 21, San Benito, Hermosillo · <a href="tel:+526623800030">662 380 0030</a></p>\n'
        f'          </div>\n          <div class="centro-fotos aparece">{foto}</div>\n        </div>\n      </div>\n    </section>'
    )


def a_subpagina(fragmento):
    f = re.sub(r'href="#inicio"', 'href="../"', fragmento)
    f = re.sub(r'href="#', 'href="../#', f)
    f = re.sub(r'href="(residencial|centro-medico|emt)/"', r'href="../\1/"', f)
    f = re.sub(r'(src|href)="(img|pdf)/', r'\1="../\2/', f)
    return f


def subpagina(html, p):
    cabeza = re.search(r"<head>.*?</head>", html, re.S).group(0)
    cabeza = re.sub(r"<title>.*?</title>", f"<title>{esc(p['titulo'])}</title>", cabeza)
    cabeza = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(p["descripcion"])}">', cabeza)
    miga = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": NOMBRE, "item": SITIO},
            {"@type": "ListItem", "position": 2, "name": p["miga"], "item": SITIO + p["ruta"]},
        ],
    }
    cabeza = re.sub(r"<!-- SEO -->.*?<!-- /SEO -->", lambda _: bloque_seo(p, miga), cabeza, flags=re.S)
    cabeza = cabeza.replace('href="estilos.css', 'href="../estilos.css')
    cabeza = re.sub(r'href="img/', 'href="../img/', cabeza)

    encabezado = re.search(r'<header class="encabezado">.*?</header>', html, re.S).group(0)
    pie = re.search(r'<footer class="pie">.*?</div>\s*(?=<script)', html, re.S).group(0)
    scripts = "".join(re.findall(r'\s*<script src="[^"]*"></script>', html))

    partes = []
    for ident in p["secciones"]:
        s = seccion_emt(html) if ident == "emt" else seccion(html, ident)
        if not partes:  # la primera sección lleva el único h1 de la página
            s = re.sub(r"<h2 class=\"titular([^\"]*)\">(.*?)</h2>", r'<h1 class="titular\1">\2</h1>', s, count=1, flags=re.S)
        partes.append(s)

    cuerpo = (
        '<body class="subpagina">\n  ' + encabezado + '\n\n  <main id="inicio">\n    '
        + "\n\n    ".join(partes) + "\n  </main>\n\n  " + pie + scripts + "\n</body>"
    )
    cuerpo = a_subpagina(cuerpo).replace('<script src="', '<script src="../')
    return '<!DOCTYPE html>\n<html lang="es-MX">\n' + cabeza + "\n" + cuerpo + "\n</html>\n"


def main():
    html = INDEX.read_text(encoding="utf-8")
    inicio = PAGINAS[0]
    if "<!-- SEO -->" not in html:
        raise SystemExit("Falta el bloque <!-- SEO --> <!-- /SEO --> en el <head> de index.html")
    html = re.sub(r"<!-- SEO -->.*?<!-- /SEO -->", lambda _: bloque_seo(inicio), html, flags=re.S)
    INDEX.write_text(html, encoding="utf-8", newline="\n")

    for p in PAGINAS:
        imagen_og(p["foto"], p["og"])
        if p["ruta"]:
            carpeta = RAIZ / p["ruta"]
            carpeta.mkdir(exist_ok=True)
            (carpeta / "index.html").write_text(subpagina(html, p), encoding="utf-8", newline="\n")

    hoy = date.today().isoformat()
    urls = "".join(f"  <url><loc>{SITIO}{p['ruta']}</loc><lastmod>{hoy}</lastmod></url>\n" for p in PAGINAS)
    (RAIZ / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
        encoding="utf-8", newline="\n")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITIO}sitemap.xml\n", encoding="utf-8", newline="\n")
    print("Listo:", ", ".join(SITIO + p["ruta"] for p in PAGINAS))


if __name__ == "__main__":
    main()
