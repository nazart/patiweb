"""Servidor local de Playwright con los mismos tipos de archivo en Windows y Linux."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class SiteHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".webp": "image/webp",
        ".woff2": "font/woff2",
        ".js": "text/javascript",
    }


class TestServer(ThreadingHTTPServer):
    # Varias páginas solicitan sus imágenes y fuentes al mismo tiempo.
    request_queue_size = 128


if __name__ == "__main__":
    web = Path(__file__).resolve().parents[2] / "web"
    with TestServer(("127.0.0.1", 4173), partial(SiteHandler, directory=web)) as server:
        server.serve_forever()
