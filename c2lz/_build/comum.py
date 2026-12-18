"""Pedaços comuns das páginas (cabeçalho, rodapé, <head>). Usado por build.py."""
import hashlib, pathlib
FORM = "/formulario-planejamento-financeiro.html"
_ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"

def v(nome):
    """Carimbo de versão: muda quando o arquivo muda, evitando CSS/JS antigo em cache."""
    return hashlib.md5((_ASSETS / nome).read_bytes()).hexdigest()[:8]

def head(titulo, desc, extra=""):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#01281E">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/c2lz/brand/simbolo-c2.png">
<link rel="stylesheet" href="/c2lz/assets/site.css?v={v("site.css")}">
{extra}
</head>
<body>
'''

def nav(ativo=""):
    def a(href, txt, chave, cls=""):
        cur = ' aria-current="page"' if chave == ativo else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{cur}>{txt}</a>'
    return f'''<header class="site-nav"><div class="wrap">
  <a class="brand" href="/c2lz/" aria-label="C2LZ Capital Partners — início"><img src="/c2lz/brand/simbolo-c2.png" alt="C2LZ"><span>CAPITAL PARTNERS</span></a>
  <button class="menu-btn" aria-label="Abrir menu" aria-expanded="false" onclick="var l=document.getElementById('links');var o=l.classList.toggle('aberto');this.setAttribute('aria-expanded',o)">&#9776;</button>
  <nav class="links" id="links">
    {a("/c2lz/", "Início", "home")}
    {a("/c2lz/a-c2lz/", "A C2LZ", "a-c2lz")}
    {a("/c2lz/produtos/", "Produtos", "produtos")}
    {a(FORM, "Planejamento", "form", "cta")}
  </nav>
</div></header>
'''

def rodape():
    return '''<footer class="site-foot"><div class="wrap">
  <img class="logo" src="/c2lz/brand/logo-c2lz-eqi-escuro.png" alt="C2LZ Capital Partners — AI contratado EQI">
  <div class="contato">
    <a href="mailto:diretoria@c2lz.com.br">diretoria@c2lz.com.br</a><br>
    <a href="https://c2lz.com.br">c2lz.com.br</a> · <a href="https://instagram.com/diretoria.c2">@diretoria.c2</a>
  </div>
  <p class="aviso">Conteúdo informativo, sem caráter de recomendação de investimento. Investimentos envolvem riscos. Simulações são ilustrativas, dependem das premissas informadas e não representam promessa de resultado.</p>
</div></footer>
'''
