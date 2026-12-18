from comum import *

# slug, título, subtítulo (texto do pedido), resumo do card
PRODUTOS = [
 ("investimentos", "Investimentos", "Traga seus investimentos para cá", "Carteiras simples, conservadoras e com sentido. Fee based: sem conflito de interesse."),
 ("seguros", "Seguros", "Seguro de vida", "Proteção que sustenta o plano e dá liquidez à sucessão."),
 ("plano-de-saude", "Plano de saúde", "Cuidado com a saúde, dentro do plano financeiro", "Saúde protegida para que um imprevisto não desmonte o patrimônio."),
 ("plano-de-saude-empresas", "Plano de saúde para empresas", "Benefício para sua equipe, custo sob controle", "Saúde corporativa pensada junto com o caixa da empresa."),
 ("consorcio", "Consórcio", "Alavancagem patrimonial. Conheça as estratégias", "A carta que compra o imóvel, o aluguel que paga a próxima carta."),
 ("planejamento-financeiro", "Planejamento financeiro", "Raio X completo das suas finanças", "Plano traçado de acordo com o que você tem, o que busca e o seu perfil."),
 ("holding-patrimonial", "Holding patrimonial", "Organização e proteção do patrimônio", "Estrutura para organizar bens, reduzir atrito na sucessão e dar governança à família."),
 ("eficiencia-tributaria", "Eficiência tributária", "Pagar o imposto devido — e nenhum a mais", "Revisão da estrutura para que o imposto seja o necessário, no momento certo."),
 ("fundos-de-divida", "Estruturação de fundos de dívida", "Fundos de dívida estruturados", "Estrutura para captar ou alocar com governança, indo ao encontro do caixa da empresa."),
 ("fluxo-de-caixa", "Fluxo de caixa", "Enxergar para onde o dinheiro vai", "O ponto de partida de tudo: o caixa livre que financia os seus objetivos."),
]
PILAR_PADRAO = ("Eficiência tributária", "Aumento do patrimônio", "Sucessão")

def lista():
    h = head("Produtos — C2LZ Capital Partners", "Para você ou para sua empresa: investimentos, seguros, consórcio, planejamento financeiro, holding patrimonial e mais.")
    h += nav("produtos")
    h += '''<main>
<section class="prod-hero dotgrid" style="padding-bottom:64px">
  <div class="wrap">
    <p class="crumb"><a href="/c2lz/">Início</a> &nbsp;/&nbsp; Produtos</p>
    <p class="eyebrow">Produtos</p>
    <h1 style="font-size:clamp(34px,5.4vw,60px);max-width:900px">PARA VOCÊ OU PARA SUA EMPRESA</h1>
    <p class="lede" style="margin-top:18px">Cada solução existe para um dos três objetivos da C2LZ: <b>eficiência tributária</b>, <b>aumento do patrimônio</b> e <b>sucessão</b>.</p>
    <p class="lede" style="margin-top:14px">No fim, o objetivo é <b>fazer sobrar mais dinheiro</b> para ter mais dinheiro para investir e <b>aumentar o patrimônio</b>.</p>
    <div class="prod-grid">
'''
    for i, (slug, tit, sub, resumo) in enumerate(PRODUTOS, 1):
        h += f'''      <a class="prod" href="/c2lz/produtos/{slug}/"><span class="n">{i:02d}</span><h3>{tit}</h3><p><b style="color:var(--tinta);font-weight:700">{sub}.</b> {resumo}</p><span class="seta">Saiba mais &rarr;</span></a>\n'''
    h += '''    </div>
  </div>
</section>
</main>
''' + rodape() + "</body>\n</html>\n"
    return h

def pagina_produto(slug, corpo, extra_head="", extra_fim=""):
    p = next(x for x in PRODUTOS if x[0] == slug)
    _, tit, sub, resumo = p
    h = head(f"{tit} — C2LZ Capital Partners", f"{sub}. {resumo}", extra_head)
    h += nav("produtos")
    h += f'''<main>
<section class="prod-hero dotgrid">
  <div class="wrap">
    <p class="crumb"><a href="/c2lz/">Início</a> &nbsp;/&nbsp; <a href="/c2lz/produtos/">Produtos</a> &nbsp;/&nbsp; {tit}</p>
    <p class="eyebrow">Para você ou para sua empresa</p>
    <h1>{tit}</h1>
    <p class="lede">{sub}. {resumo}</p>
  </div>
</section>
{corpo}
<section class="cta-final"><div class="wrap">
  <h2>Vamos olhar para a sua realidade e traçar o seu plano.</h2>
  <a class="btn primario" href="{FORM}">Preencher o formulário inicial &rarr;</a>
  <p class="aviso-box" style="margin:26px auto 0">Conteúdo informativo, sem caráter de recomendação de investimento. Investimentos envolvem riscos.</p>
</div></section>
</main>
''' + rodape() + extra_fim + "</body>\n</html>\n"
    return h

def pilares(a, b, c):
    t = PILAR_PADRAO
    return f'''<section class="bloco"><div class="wrap">
  <p class="eyebrow">Pelos pilares da C2LZ</p>
  <h2>Como isso trabalha por você</h2>
  <div class="pilares3">
    <div class="card"><h4>{t[0]}</h4><p>{a}</p></div>
    <div class="card"><h4>{t[1]}</h4><p>{b}</p></div>
    <div class="card"><h4>{t[2]}</h4><p>{c}</p></div>
  </div>
</div></section>'''

def bloco(tit, *paras, destaque=None):
    d = f'<p class="destaque">{destaque}</p>' if destaque else ""
    ps = "".join(f"<p>{x}</p>" for x in paras)
    return f'<section class="bloco"><div class="wrap"><h2>{tit}</h2>{d}{ps}</div></section>'
