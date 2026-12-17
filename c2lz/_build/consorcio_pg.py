from conteudo import *

def campo(id, rot, val, tipo="number", step="any"):
    return f'<div><label for="{id}">{rot}</label><input id="{id}" type="{tipo}" step="{step}" value="{val}" inputmode="decimal"></div>'
def sel(id, rot, opcoes, val):
    o = "".join(f'<option{" selected" if x == val else ""}>{x}</option>' for x in opcoes)
    return f'<div><label for="{id}">{rot}</label><select id="{id}">{o}</select></div>'

def consorcio():
    c = bloco("O sentido da estratégia",
        "No consórcio não há juros: há <b>taxa de administração e fundo de reserva</b> (23% no total, no simulador da HS Consórcios). A carta de crédito é corrigida uma vez por ano e, ao ser contemplada, vira poder de compra.",
        "A alavancagem patrimonial acontece quando essa carta compra um imóvel que gera renda — e essa renda ajuda a pagar a próxima carta.",
        destaque="O aluguel do imóvel contemplado paga a próxima carta.")
    c += '''<section class="bloco" style="padding-top:0;border-top:0"><div class="wrap">
  <h2>Como funciona, em 4 passos</h2>
  <ol class="passos">
    <li><b>Você começa uma carta.</b> Carta de R$ 500 mil, parcela inicial de R$ 1.397,73 (meia parcela), com correção anual da carta.</li>
    <li><b>A carta é contemplada</b> por sorteio ou lance. No lance embutido (30% no simulador), o crédito liberado é 70% da carta atualizada.</li>
    <li><b>O imóvel é comprado</b> com o crédito e passa a gerar aluguel.</li>
    <li><b>O aluguel paga a próxima carta.</b> Quando a renda cobre a parcela de uma nova carta, ela começa — e o ciclo se repete.</li>
  </ol>
</div></section>'''
    c += '''<section class="bloco" id="simulador"><div class="wrap">
  <p class="eyebrow">Simulação · horizonte de 10 anos</p>
  <h2>Veja as cartas rodando</h2>
  <p>Exemplo: uma pessoa que “sobra” <b>R$ 5.000</b> por mês. <b>R$ 1.500</b> vão para a carta (a parcela inicial é de <b id="kpiParcela">R$ 1.397,73</b>) e o restante vai para o mercado financeiro, em uma carteira de investimentos. Aperte “Rodar” e acompanhe mês a mês.</p>
  <div class="sim">
    <div class="sim-presets">
      <button type="button" data-p="lance18">Lance aos 18 meses</button>
      <button type="button" data-p="planilha">Lance aos 26 meses (exemplo da planilha)</button>
      <button type="button" data-p="sorteio60">Sorteio aos 60 meses</button>
    </div>
    <div class="sim-grid">
      <form class="card" id="simForm" onsubmit="return false">
        <h4>Consórcio (HS Consórcios)</h4>
        ''' + campo("credito", "Crédito da carta (R$)", 500000) + campo("taxa", "Taxa adm. + fundo de reserva (%)", 23) + campo("corr", "Correção da carta (% a.a.)", 5) + campo("prazo", "Prazo (meses)", 220) + sel("tipo", "Tipo de parcela", ["Meia", "Cheia"], "Meia") + campo("lance", "Lance embutido (%)", 30) + sel("modo", "Contemplação por", ["Lance", "Sorteio"], "Lance") + campo("contemp", "Mês da contemplação (de cada carta)", 26) + '''
        <h4>Imóvel e investimento</h4>
        ''' + campo("aluguel", "Aluguel (% a.m. do valor)", 0.5) + campo("vac", "Vacância e custos do aluguel (%)", 10) + campo("valoriz", "Valorização do imóvel (% a.a.)", 5) + campo("rend", "Rendimento da carteira (% a.a.)", 13) + '''
        <h4>Você</h4>
        ''' + campo("sobra", "Quanto sobra por mês (R$)", 5000) + campo("orc", "Destinado à carta (R$/mês)", 1500) + '''
        <p class="sim-tag">Dados de consórcio, parcela, correção e lance vêm do simulador da HS. Aluguel, vacância, valorização e rendimento são premissas ilustrativas — ajuste à sua realidade.</p>
      </form>
      <div>
        <div class="card">
          <div class="play-row">
            <button class="btn primario" id="play" type="button">▶ Rodar a simulação</button>
            <input id="mes" type="range" min="1" max="120" value="120" aria-label="Mês da simulação">
            <span id="mesOut">Ano 10 · mês 120</span>
          </div>
          <div class="kpis">
            <div><span>Cartas</span><b id="kCartas">0</b></div>
            <div><span>Imóveis</span><b id="kImv">0</b></div>
            <div><span>Aluguel/mês</span><b id="kAluguel">R$ 0</b></div>
            <div><span>Parcelas/mês</span><b id="kParcelas">R$ 0</b></div>
            <div><span>Sai do seu bolso/mês</span><b id="kBolso">R$ 0</b></div>
            <div><span>Imóveis + carteira</span><b id="kPat">R$ 0</b></div>
          </div>
          <div class="cadeia" id="cadeia" aria-live="polite"></div>
          <svg class="grafico" viewBox="0 0 640 260" role="img" aria-label="Evolução do patrimônio estimado em 10 anos"><g id="graf"></g><line id="cursor" x1="40" y1="12" x2="40" y2="230" stroke="#fff" stroke-width="1" opacity=".5"/></svg>
          <div class="legenda"><span><i style="background:#C99D66"></i>Imóveis (valor estimado)</span><span><i style="background:#009E76"></i>Carteira de investimentos</span><span><i style="background:none;border:1.5px dashed #fff"></i>Referência: mesma sobra 100% na carteira</span></div>
          <div class="resumo" id="resumo"></div>
        </div>
      </div>
    </div>
    <p class="aviso-box">Simulação ilustrativa. Resultados dependem das premissas informadas (aluguel, vacância, valorização, rendimento, momento da contemplação) e não são garantidos. A contemplação por sorteio ou lance é incerta. Parcelas e regras seguem o regulamento de cada grupo; não consideram impostos, ITBI, escrituração e taxas de transferência. Sem caráter de recomendação. Confirme condições com a administradora.</p>
  </div>
</div></section>'''
    c += pilares(
        "Imóvel adquirido com crédito de consórcio e renda de aluguel: a estrutura deve ser desenhada com o tributário em mente (pessoa física ou holding).",
        "A carta transforma uma parcela mensal em um bem que gera renda — e a renda alimenta a próxima carta. É assim que o patrimônio cresce por camadas.",
        "Imóveis e cartas podem ser organizados desde já para a transmissão, inclusive em holding patrimonial.")
    return pagina_produto("consorcio", c, CSS_PROD, '<script src="/c2lz/assets/consorcio.js"></script>\n')
