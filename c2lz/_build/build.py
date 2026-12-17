"""Gera as páginas estáticas do site C2LZ. Uso: python3 c2lz/_build/build.py (a partir da raiz do repositório)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import home, a_c2lz, produtos, conteudo, consorcio_pg

RAIZ = os.path.join(os.path.dirname(__file__), "..")
def grava(rel, html):
    p = os.path.join(RAIZ, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html); print("ok", rel)

grava("index.html", home.pagina())
grava("a-c2lz/index.html", a_c2lz.pagina())
grava("produtos/index.html", produtos.lista())
grava("produtos/investimentos/index.html", conteudo.investimentos())
grava("produtos/seguros/index.html", conteudo.seguros())
grava("produtos/consorcio/index.html", consorcio_pg.consorcio())
for slug, args in conteudo.GENERICAS.items():
    grava(f"produtos/{slug}/index.html", conteudo.generica(slug, *args))
s, *args = conteudo.PLANEJ
grava(f"produtos/{s}/index.html", conteudo.generica(s, *args))
