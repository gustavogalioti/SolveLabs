"""Gera /c2lz/a-c2lz/index.html a partir do conteúdo original do site (fonte_a_c2lz.html),
reaplicando a identidade do Kit de marca e trocando o menu superior por menu lateral flutuante."""
import re
from comum import *

MAPA_CORES = {
  "#0D3025":"#01281E", "#143B2E":"#07352A", "#1A4637":"#0C4033", "#2B5F4A":"#1F5545",
  "#F6F4EC":"#FFFFFF", "#94A89E":"#B9CBC4", "#62786D":"#7E968D",
  "#D9A650":"#C99D66", "#E6C07F":"#DDB985", "#34D3A0":"#009E76", "#D5DDD8":"#D4D4D4", "#E7EAF0":"#D4D4D4",
  "#14171F":"#07352A", "#0C2A20":"#0C4033", "#082018":"#07352A", "#17382C":"#1F5545",
  "rgba(217,166,80":"rgba(201,157,102", "rgba(52,211,160,0.16)":"rgba(201,157,102,0.14)", "rgba(52,211,160":"rgba(0,158,118",
  "--blue-bright":"--gold-bright", "--blue":"--gold",
}

def pagina():
    src = open(__file__.replace("a_c2lz.py", "fonte_a_c2lz.html"), encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
    # remove blocos que agora vivem em site.css (menu superior, capa, rodapé)
    css = re.sub(r"  /\* -+ NAV -+ \*/.*?(?=  section\{padding)", "", css, flags=re.S)
    css = re.sub(r"  /\* -+ HERO -+ \*/.*?(?=  /\* -+ QUEM SOMOS)", "", css, flags=re.S)
    css = re.sub(r"  footer\{.*?\n(?=</style>|$)", "", css, flags=re.S)
    css = re.sub(r"  footer img\{.*?\n", "", css); css = re.sub(r"  footer p\{.*?\n", "", css)
    # fontes: Helvetica (Arial na ausência)
    css = re.sub(r"font-family:\s*'(?:Space Grotesk|Inter|Michroma)'[^;}]*", "font-family:var(--fonte)", css)
    body = src[src.index("<!-- QUEM SOMOS -->"):src.index("<footer>")]
    script = re.search(r"<script>(.*?)</script>", src, re.S).group(1)
    script = script[:script.index("// active nav link on scroll")]
    for a, b in MAPA_CORES.items():
        css = css.replace(a, b); body = body.replace(a, b); script = script.replace(a, b)
    # SVG / JS: fonte
    body = re.sub(r'font-family="(?:Space Grotesk|Inter)"', 'font-family="Helvetica, Arial, sans-serif"', body)
    script = re.sub(r'font-family="(?:Space Grotesk|Inter)"', 'font-family="Helvetica, Arial, sans-serif"', script)
    script = script.replace("'Space Grotesk'", "'Helvetica'").replace("'Inter'", "'Helvetica'")
    body = body.replace('href="/formulario-planejamento-financeiro.html"', f'href="{FORM}"')

    lateral = '''
<aside class="sidemenu" aria-label="Seções de A C2LZ">
  <p class="sm-tit">A C2LZ</p>
  <a href="#quemsomos" data-s="quemsomos"><i></i><span>Quem somos</span></a>
  <a href="#pilares" data-s="pilares"><i></i><span>Pilares</span></a>
  <a href="#fluxo" data-s="fluxo"><i></i><span>Como se conecta</span></a>
  <a href="#fases" data-s="fases"><i></i><span>Sua fase</span></a>
  <a href="#projecao" data-s="projecao"><i></i><span>Projeção</span></a>
</aside>
'''
    extra_css = '''
  /* ---- tipografia da marca ---- */
  h1,h2,h3,h4,.pilar-title,.result-value,.dd-result-value{letter-spacing:-0.025em}
  .eyebrow,.pilar-num,.fase-tag,.dd-eyebrow{letter-spacing:.28em}
  /* ---- menu lateral flutuante ---- */
  .sidemenu{position:fixed;left:22px;top:50%;transform:translateY(-50%);z-index:55;display:flex;flex-direction:column;gap:4px;
    background:rgba(1,40,30,.82);backdrop-filter:blur(10px);border:1px solid var(--panel-border);border-radius:18px;padding:16px 14px 14px}
  .sidemenu .sm-tit{font-size:10px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin:0 8px 8px}
  .sidemenu a{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink-muted);font-size:13px;font-weight:700;padding:9px 10px;border-radius:10px;transition:.2s}
  .sidemenu a i{width:7px;height:7px;border-radius:50%;border:1.5px solid var(--ink-faint);flex:none;transition:.2s}
  .sidemenu a:hover{color:var(--ink);background:var(--panel-2)}
  .sidemenu a.on{color:var(--ink);background:var(--panel-2)}
  .sidemenu a.on i{background:var(--gold);border-color:var(--gold);box-shadow:0 0 0 4px rgba(201,157,102,.2)}
  @media(max-width:1380px){.sidemenu span{display:none}.sidemenu{padding:14px 10px}.sidemenu .sm-tit{display:none}.sidemenu a{padding:10px}}
  @media(max-width:860px){
    .sidemenu{top:auto;bottom:14px;left:50%;transform:translateX(-50%);flex-direction:row;border-radius:100px;padding:6px;gap:2px}
    .sidemenu a{padding:11px 13px}
  }
  .closing{text-align:center;padding:70px 0 40px}
  .closing p{font-size:clamp(20px,2.6vw,26px);font-weight:700;letter-spacing:-.02em;max-width:600px;margin:0 auto 6px}
  .closing .tag{color:var(--ink-faint);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin-top:18px}
  .cta-btn{display:inline-block;margin-top:30px;background:var(--gold);color:var(--bg);text-decoration:none;font-weight:700;font-size:15px;
    padding:16px 34px;border-radius:100px;transition:.15s;box-shadow:0 10px 30px rgba(201,157,102,.28)}
  .cta-btn:hover{background:var(--gold-bright);transform:translateY(-2px)}
  #quemsomos{padding-top:64px}
'''
    spy = '''
// menu lateral: destaca a seção visível
(function(){
  const links=[...document.querySelectorAll('.sidemenu a')];
  const mapa=new Map(links.map(a=>[a.dataset.s,a]));
  const io=new IntersectionObserver(es=>{
    es.forEach(e=>{ if(e.isIntersecting){ links.forEach(a=>a.classList.remove('on')); const a=mapa.get(e.target.id); if(a)a.classList.add('on'); } });
  },{rootMargin:'-35% 0px -55% 0px'});
  mapa.forEach((a,id)=>{ const s=document.getElementById(id); if(s) io.observe(s); });
})();
'''
    h = head("A C2LZ — C2LZ Capital Partners", "Quem somos, os pilares, como tudo se conecta, a sua fase e uma projeção ilustrativa.",
             '<style>' + css + extra_css + '</style>')
    # :root do conteúdo original usa as variáveis antigas; alias para os tokens novos
    h = h.replace("<style>", "<style>\n  :root{--bg:var(--verde);--panel:var(--verde-2);--panel-2:var(--verde-3);--panel-border:var(--linha);--ink:#fff;--ink-muted:var(--tinta-2);--ink-faint:var(--tinta-3);--gold:#C99D66;--gold-bright:#DDB985;--equity:#C99D66;--investimentos:#D4D4D4;--imobiliario:#009E76}\n", 1)
    h = re.sub(r"  :root\{\s*--bg: .*?\n  \}\n", "", h, flags=re.S)  # remove :root original
    h += nav("a-c2lz") + lateral + body + rodape() + "<script>" + script + spy + "</script>\n</body>\n</html>\n"
    return h
