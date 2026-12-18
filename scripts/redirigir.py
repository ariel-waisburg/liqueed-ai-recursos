"""Prepara las páginas de GitHub Pages para conservar los enlaces compartidos."""

from pathlib import Path
import re
from unicodedata import normalize
from urllib.parse import quote

BASE = "https://web-liqueed.vercel.app/recursos-ia"
PUBLIC = Path("public")


def redirigir(archivo: Path):
    ruta = archivo.relative_to(PUBLIC).with_suffix("")
    if ruta.name == "index":
        ruta = ruta.parent
    destino = BASE + "".join("/" + quote(normalize("NFC", parte), safe=",()") for parte in ruta.parts)

    # Mantener las vistas previas de Quartz para clientes que no ejecutan JavaScript.
    cabecera = archivo.read_text(encoding="utf-8").partition("</head>")[0]
    etiquetas = re.findall(
        r'<title>.*?</title>|<meta (?:name|property)="(?:description|og:(?!url)|twitter:(?!domain|url))[^"]*"[^>]*>',
        cabecera, re.S,
    )
    archivo.write_text(f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{destino}">
<meta property="og:url" content="{destino}">
{"".join(etiquetas)}
<script>location.replace(document.querySelector('link[rel="canonical"]').href + location.search + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url={destino}"></noscript>
</head>
<body><a href="{destino}">Ir a Recursos de IA de liqueed</a></body>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    if not (PUBLIC / "index.html").is_file():
        raise SystemExit("Falta public/index.html. Ejecutá primero el build de Quartz.")
    paginas = [p for p in PUBLIC.rglob("*.html") if p != PUBLIC / "404.html"]
    for pagina in paginas:
        redirigir(pagina)
    print(f"{len(paginas)} redirecciones a {BASE}")
