from comum import *

def pagina():
    extra = f'<link rel="stylesheet" href="/c2lz/assets/voce3d.css?v={v("voce3d.css")}">'
    h = head("C2LZ Capital Partners", "Um ecossistema financeiro único, pensado para acompanhar cada fase da sua jornada — da geração de caixa à sucessão.", extra)
    h += nav("home")
    h += '''
<section id="capa" class="dotgrid">
  <div class="glow"></div><div class="glow b"></div>
  <img class="lockup" src="/c2lz/brand/logo-c2lz-eqi-escuro.png" alt="C2LZ Capital Partners — AI contratado EQI">
  <p class="kicker">Um <b>ecossistema financeiro único</b>, pensado para acompanhar cada fase da sua jornada — da geração de caixa à sucessão.</p>
  <p class="sub">Histórias que atravessam gerações.</p>
  <div class="acoes">
    <a class="btn primario" href="/c2lz/a-c2lz/">Conheça a C2 &rarr;</a>
    <a class="btn vazado" href="/c2lz/produtos/">Ver produtos</a>
  </div>
  <button type="button" class="btn vazado ajuda" id="abrirContato">Nos conte o que precisa: como podemos ajudar você ou seu negócio?</button>
</section>

<section id="voce" class="dotgrid" style="border-top:1px solid var(--linha)">
  <div class="wrap">
    <p class="eyebrow">Você no centro</p>
    <h2 class="headline">No centro de tudo, você. Ao redor, o que a C2LZ abraça.</h2>
    <p class="lede">Investimentos, seguro, patrimônio imobiliário e o seu caixa (<b>equity</b>) trabalham juntos em torno do que você busca. Clique em um pilar para se aprofundar.</p>

    <div id="voce3d">
      <div class="v3-barra">
        <button class="v3-voltar" type="button" disabled>&larr; Voltar</button>
        <div class="v3-trilha"></div>
      </div>
      <div class="v3-palco">
        <aside class="v3-painel" aria-live="polite"></aside>
      </div>
      <p class="v3-ajuda">Arraste para girar · clique em um planeta para aproximar · <b>Voltar</b> ou Esc sobe um nível.</p>
      <div class="v3-topicos" aria-label="Tópicos"></div>
      <noscript><p class="lede">Ative o JavaScript para ver o mapa interativo. Pilares: Investimentos, Seguro, Patrimônio imobiliário e Equity.</p></noscript>
    </div>

    <div class="aposentar" id="aposentar">
      <div>
        <p class="eyebrow">A pergunta que guia tudo</p>
        <h3>Quando você quer se aposentar — e ganhando quanto?</h3>
        <p class="lede">É isso que vamos traçar para você. Diga o que você imagina; o plano é desenhado a partir da sua realidade, do que você busca e do seu perfil.</p>
      </div>
      <form class="card campos" id="formApos">
        <div class="campo"><label for="idadeApos">Idade em que quer se aposentar</label>
          <div class="linha-in"><input id="idadeApos" type="number" min="30" max="90" inputmode="numeric" placeholder="60"><span class="suf">anos</span></div></div>
        <div class="campo"><label for="rendaApos">Renda mensal desejada</label>
          <div class="linha-in"><span class="pre">R$</span><input id="rendaApos" type="number" min="0" step="500" inputmode="numeric" placeholder="20000"></div></div>
        <button class="btn primario" type="submit" style="justify-content:center">Traçar meu plano &rarr;</button>
      </form>
    </div>
  </div>
</section>

<section style="border-top:1px solid var(--linha)">
  <div class="wrap">
    <p class="eyebrow">Para ir além</p>
    <div class="prod-grid" style="margin-top:0">
      <a class="prod" href="/c2lz/a-c2lz/"><span class="n">01</span><h3>A C2LZ</h3><p>Quem somos, os pilares, como tudo se conecta e a sua fase.</p><span class="seta">Conhecer &rarr;</span></a>
      <a class="prod" href="/c2lz/produtos/"><span class="n">02</span><h3>Produtos</h3><p>Para você ou para sua empresa: do investimento à holding patrimonial.</p><span class="seta">Ver produtos &rarr;</span></a>
      <a class="prod" href="/formulario-planejamento-financeiro.html"><span class="n">03</span><h3>Planejamento financeiro</h3><p>Raio X completo das suas finanças. Comece pelo formulário inicial.</p><span class="seta">Preencher &rarr;</span></a>
    </div>
  </div>
</section>
'''
    h += '''<dialog class="contato" id="dlgContato" aria-labelledby="tContato">
  <button type="button" class="fechar" aria-label="Fechar" id="fecharContato">&times;</button>
  <h2 id="tContato">Nos conte o que precisa</h2>
  <p class="msg" style="margin-top:0">Como podemos ajudar você ou seu negócio? Retornamos o mais breve possível.</p>
  <form id="formContato">
    <label for="cNome">Nome</label><input id="cNome" name="nome" required autocomplete="name" maxlength="120">
    <label for="cTel">Telefone (WhatsApp)</label><input id="cTel" name="telefone" type="tel" required autocomplete="tel" maxlength="30">
    <label for="cEmail">E-mail</label><input id="cEmail" name="email" type="email" required autocomplete="email" maxlength="160">
    <label for="cMsg">O que você precisa / sua situação</label><textarea id="cMsg" name="mensagem" required maxlength="2000"></textarea>
    <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="msg" id="msgContato" role="status"></p>
    <button class="btn primario" type="submit" id="enviaContato" style="margin-top:16px;width:100%;justify-content:center">Enviar</button>
  </form>
</dialog>
'''
    h += rodape()
    h += '''<script>
document.getElementById('formApos').addEventListener('submit',function(e){
  e.preventDefault();
  var i=document.getElementById('idadeApos').value,r=document.getElementById('rendaApos').value,q=[];
  if(i)q.push('aposentadoria='+encodeURIComponent(i)); if(r)q.push('renda='+encodeURIComponent(r));
  location.href='/formulario-planejamento-financeiro.html'+(q.length?'?'+q.join('&'):'');
});
</script>
<script src="/c2lz/assets/contato.js?v='''+v("contato.js")+'''"></script>
<script type="module" src="/c2lz/assets/voce3d.js"></script>
</body>
</html>
'''
    return h
