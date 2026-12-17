from produtos import *

CSS_PROD = '<link rel="stylesheet" href="/c2lz/assets/produtos.css">'

def investimentos():
    c = bloco("Como olhamos para o portfólio",
        "Conservadorismo e simplicidade. Não precisamos de portfólios cheios de produtos — montamos carteiras que fazem sentido: em que você enxerga o rendimento e entende o porquê de cada posição.",
        destaque="No fim, o simples sempre vence.")
    c += '''<section class="bloco" style="padding-top:0;border-top:0"><div class="wrap">
  <div class="ilus">
    <div class="col"><h4>Carteira cheia de produtos</h4>
      <div class="caos">''' + "<i></i>" * 26 + '''</div>
      <p class="leg">Muito ruído, custo escondido e difícil de entender.</p></div>
    <div class="col bom"><h4>Carteira com sentido</h4>
      <div class="simples">
        <div><b style="width:46%"></b>Reserva</div>
        <div><b style="width:62%"></b>Objetivo de médio prazo</div>
        <div><b style="width:78%"></b>Longo prazo</div>
      </div>
      <p class="leg">Ilustração conceitual: poucos blocos, cada um ligado a um objetivo.</p></div>
  </div>
</div></section>'''
    c += bloco("Fee based: sem conflito de interesse",
        "Nosso objetivo é entregar rendimento — entregar o que a pessoa busca. <b>Não ganhamos com a venda de produtos.</b> Por isso, a recomendação só existe se fizer sentido para o seu plano.",
        "Traga seus investimentos para cá: olhamos o que você tem hoje, organizamos, simplificamos e acompanhamos.")
    c += pilares(
        "Uma carteira enxuta reduz custo e giro desnecessário, e respeita a tributação de cada produto na hora de aportar e resgatar.",
        "Disciplina e simplicidade: a carteira trabalha pelo objetivo, com aportes constantes e sem depender de modismos.",
        "Carteira simples é carteira que a família entende — e que pode ser transmitida com menos atrito, junto com seguro e, quando fizer sentido, holding.")
    return pagina_produto("investimentos", c, CSS_PROD)

def seguros():
    c = bloco("Para que serve",
        "O seguro de vida protege o plano. Se o provedor da família ou o sócio da empresa falta, a renda para — mas as contas, os projetos e os compromissos continuam.",
        "Ele entrega dinheiro a quem você escolher, quando mais precisa, para que ninguém tenha que desmontar investimentos ou vender patrimônio às pressas.",
        destaque="Sucessão começa na liquidez.")
    c += '''<section class="bloco" style="padding-top:0;border-top:0"><div class="wrap">
  <div class="ilus">
    <div class="col"><h4>Sem seguro</h4><div class="renda sem">''' + "<i></i>" * 14 + '''</div>
      <p class="leg">A renda da família após o imprevisto cai.</p></div>
    <div class="col bom"><h4>Com seguro</h4><div class="renda com">''' + "<i></i>" * 14 + '''</div>
      <p class="leg">O capital segurado mantém a família de pé. Ilustração conceitual, sem valores.</p></div>
  </div>
  <div class="exemplos">
    <div class="card"><span class="tag">Exemplo 1</span><h4>Quem sustenta a casa</h4><p>Uma família vive da renda de uma pessoa. Se ela falta, o seguro financia o período em que a família se reorganiza, sem mexer na reserva.</p></div>
    <div class="card"><span class="tag">Exemplo 2</span><h4>Sócio da empresa</h4><p>A empresa precisa seguir de pé e o sócio que fica precisa de caixa para decidir sem pressa — inclusive para comprar a parte do outro.</p></div>
    <div class="card"><span class="tag">Exemplo 3</span><h4>Patrimônio em imóveis</h4><p>Quem herda imóvel precisa de dinheiro para inventário e impostos. Sem liquidez, a família vende às pressas. O seguro cria esse caixa.</p></div>
  </div>
  <p class="aviso-box">Exemplos ilustrativos, sem valores e sem caráter de recomendação. Condições, coberturas e carências variam conforme o produto e a seguradora.</p>
</div></section>'''
    c += pilares(
        "Em regra, o capital segurado é pago ao beneficiário sem passar pelo inventário (Código Civil, art. 794). A estrutura certa evita custo e burocracia na hora mais difícil.",
        "Protege o que foi construído: o plano de investimentos e os imóveis seguem o caminho traçado, sem serem vendidos para pagar contas.",
        "É a base da sucessão: dinheiro disponível e na mão de quem você escolheu, no tempo em que a família precisa.")
    return pagina_produto("seguros", c, CSS_PROD)

def generica(slug, para_que, a, b, c_):
    corpo = bloco("Qual o sentido", para_que)
    corpo += pilares(a, b, c_)
    corpo += '<section class="bloco"><div class="wrap"><p class="aviso-box" style="margin:0">Página em construção: vamos detalhar o conteúdo deste produto em breve. Fale com a C2LZ para entender como ele se encaixa no seu plano.</p></div></section>'
    return pagina_produto(slug, corpo)

GENERICAS = {
 "plano-de-saude": ("Saúde é um dos maiores riscos ao patrimônio. Um plano adequado evita que um imprevisto vire uma despesa que desorganiza o plano financeiro.",
   "Escolher o plano certo evita pagar por cobertura que não faz sentido — e por falta dela.", "Saúde bem coberta protege a reserva e os investimentos de despesas inesperadas.", "Cuidar da saúde da família é parte de proteger quem continua depois."),
 "plano-de-saude-empresas": ("Para a empresa, o plano de saúde é benefício, retenção de talentos e também custo. Pensamos nele junto com o fluxo de caixa.",
   "Estrutura e modalidade adequadas ajudam a manter o custo sob controle.", "Equipe protegida e retida ajuda o negócio — a principal fonte do seu patrimônio — a crescer.", "Empresa organizada e equipe amparada facilitam a continuidade do negócio."),
 "holding-patrimonial": ("A holding organiza bens e participações em uma estrutura, com regras claras para a gestão e para a transmissão aos herdeiros.",
   "A estrutura pode trazer ganhos tributários em determinados cenários; avaliamos caso a caso, com assessoria jurídica e contábil.", "Centraliza a gestão e dá governança para o patrimônio crescer de forma organizada.", "Define regras antecipadas para a transmissão, reduzindo conflito e atrito entre herdeiros."),
 "eficiencia-tributaria": ("Eficiência tributária é planejar para pagar o imposto devido, no momento certo e na estrutura certa — sem pagar a mais por falta de organização.",
   "Revisão de estruturas, produtos e momento das decisões para reduzir o custo tributário dentro da lei.", "Cada real que deixa de ir ao imposto desnecessário pode ficar trabalhando pelo seu objetivo.", "A tributação da transmissão também faz parte do plano — e é melhor desenhada com antecedência."),
 "fundos-de-divida": ("Fundos de dívida são estruturas para captar ou alocar recursos, com regras e governança definidas, conectando quem precisa de crédito a quem quer investir.",
   "A estrutura é desenhada considerando os aspectos tributários de cada parte.", "Pode abrir fontes de capital para a empresa crescer, ou novas alternativas de alocação.", "Estruturas formais dão previsibilidade e organização ao patrimônio da família e da empresa."),
 "fluxo-de-caixa": ("Tudo começa no caixa: saber quanto entra, quanto sai e quanto sobra. É o motor (equity) que financia os seus objetivos.",
   "Entender o fluxo mostra onde há custo desnecessário e como estruturar renda e despesas.", "O caixa livre é o que, bem direcionado, vira patrimônio.", "Fluxo organizado é pré-requisito para qualquer plano de sucessão."),
}
PLANEJ = ("planejamento-financeiro",
   "Um raio X completo das suas finanças. O plano é traçado de acordo com o que você tem, o que você busca e o seu perfil — e responde à pergunta: <b>quando você quer se aposentar e ganhando quanto?</b>",
   "Olhamos estrutura, produtos e decisões para você pagar o imposto devido, e só ele.", "Mostramos o caminho entre o seu patrimônio de hoje e o que você busca, com metas e prazos.", "Organizamos a transmissão ao longo do plano, e não só no fim.")
