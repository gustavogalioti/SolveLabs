// Simulador de estratégia via consórcio — premissas de consórcio extraídas do simulador da HS Consórcios
// (planilha "Simulador Cartas múltiplas"): parcela = crédito atualizado × (1+taxa) ÷ prazo (÷ 2 se meia parcela);
// crédito corrigido a cada 12 meses; lance embutido libera (1 − lance) do crédito atualizado.
// Premissas de aluguel, vacância e valorização NÃO vêm da planilha: são ajustáveis e ilustrativas.
(function () {
  const $ = id => document.getElementById(id);
  const brl = v => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL", maximumFractionDigits: 0 });
  const brl2 = v => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  const num = id => parseFloat($(id).value.replace(",", ".")) || 0;
  const H = 120; // 10 anos

  const PRESETS = {
    lance18:   { nome: "Lance aos 18 meses", modo: "Lance", contemp: 18 },
    planilha:  { nome: "Lance aos 26 meses (exemplo da planilha)", modo: "Lance", contemp: 26 },
    sorteio60: { nome: "Sorteio aos 60 meses", modo: "Sorteio", contemp: 60 },
  };

  function ler() {
    return { credito: num("credito"), taxa: num("taxa") / 100, corr: num("corr") / 100, prazo: Math.max(12, Math.round(num("prazo"))),
      tipo: $("tipo").value, lance: num("lance") / 100, contemp: Math.max(1, Math.round(num("contemp"))), modo: $("modo").value,
      aluguel: num("aluguel") / 100, vac: num("vac") / 100, valoriz: num("valoriz") / 100, rend: num("rend") / 100,
      sobra: num("sobra"), orc: num("orc") };
  }

  function simular(p) {
    const div = p.tipo === "Meia" ? 2 : 1, rm = Math.pow(1 + p.rend, 1 / 12) - 1;
    const cred = a => p.credito * Math.pow(1 + p.corr, Math.floor((a - 1) / 12));
    const parc = a => cred(a) * (1 + p.taxa) / p.prazo / div;
    const cartas = [{ ini: 1, imv: null }];
    let cart = 0, base = 0, paga = 0, rentTot = 0;
    const serie = [];
    for (let t = 1; t <= H; t++) {
      let L = 0, R = 0;
      cartas.forEach(c => {
        const a = t - c.ini + 1;
        if (a >= 1 && a <= p.prazo) L += parc(a);
        if (a === p.contemp && !c.imv) c.imv = { t, v: cred(a) * (p.modo === "Lance" ? 1 - p.lance : 1) };
        if (c.imv && t > c.imv.t) R += p.aluguel * (1 - p.vac) * c.imv.v * Math.pow(1 + p.valoriz, (t - c.imv.t) / 12);
      });
      const pay = Math.max(0, L - R); paga += pay; rentTot += R;
      cart = cart * (1 + rm) + (p.sobra - pay) + Math.max(0, R - L);
      base = base * (1 + rm) + p.sobra;
      if (p.orc + R - L >= parc(1)) cartas.push({ ini: t + 1, imv: null });
      const imv = cartas.reduce((s, c) => s + (c.imv && t >= c.imv.t ? c.imv.v * Math.pow(1 + p.valoriz, (t - c.imv.t) / 12) : 0), 0);
      serie.push({ t, n: cartas.filter(c => c.ini <= t).length, nImv: cartas.filter(c => c.imv && c.imv.t <= t).length, imv, cart, base, L, R, pay, paga, rentTot });
    }
    // compromisso restante: parcelas ainda por pagar ao fim do horizonte (sem desconto)
    let resta = 0;
    cartas.filter(c => c.ini <= H).forEach(c => { for (let a = H - c.ini + 2; a <= p.prazo; a++) resta += parc(a); });
    return { cartas, serie, resta, parc1: parc(1), parc };
  }

  let sim = null, mes = H, tocando = null;

  function recalcular() {
    const p = ler(); sim = simular(p); desenharGrafico(); atualizar(mes); resumo(p);
  }

  function resumo(p) {
    const f = sim.serie[H - 1];
    $("kpiParcela").textContent = brl2(sim.parc1);
    $("resumo").innerHTML = `
      <div class="k"><span>Cartas iniciadas em 10 anos</span><b>${f.n}</b></div>
      <div class="k"><span>Imóveis adquiridos</span><b>${f.nImv}</b></div>
      <div class="k"><span>Valor estimado dos imóveis</span><b>${brl(f.imv)}</b></div>
      <div class="k"><span>Carteira de investimentos</span><b>${brl(f.cart)}</b></div>
      <div class="k"><span>Aluguéis recebidos (líquidos)</span><b>${brl(f.rentTot)}</b></div>
      <div class="k"><span>Saiu do seu bolso para as cartas</span><b>${brl(f.paga)}</b></div>
      <div class="k aviso"><span>Parcelas ainda a pagar ao fim dos 10 anos (compromisso)</span><b>${brl(sim.resta)}</b></div>
      <div class="k ref"><span>Referência: a mesma sobra de ${brl(p.sobra)}/mês 100% na carteira</span><b>${brl(f.base)}</b></div>`;
  }

  function atualizar(m) {
    mes = m; $("mes").value = m;
    const s = sim.serie[m - 1];
    $("mesOut").textContent = `Ano ${Math.ceil(m / 12)} · mês ${m}`;
    $("kCartas").textContent = s.n; $("kImv").textContent = s.nImv; $("kAluguel").textContent = brl(s.R);
    $("kParcelas").textContent = brl(s.L); $("kBolso").textContent = brl(s.pay); $("kPat").textContent = brl(s.imv + s.cart);
    // bolinhas
    const p = ler(); let html = "";
    sim.cartas.filter(c => c.ini <= m).forEach((c, i) => {
      const a = m - c.ini + 1, contemplada = c.imv && c.imv.t <= m;
      html += `<div class="cb ${contemplada ? "ok" : "pag"}" title="Carta ${i + 1}"><span>C${i + 1}</span><small>${contemplada ? "contemplada" : "mês " + a + "/" + p.contemp}</small></div>`;
      if (contemplada) html += `<div class="seta">→</div><div class="im" title="Imóvel ${i + 1}"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z" fill="currentColor"/></svg><small>${brl(c.imv.v)}</small></div>`;
      html += `<div class="sep"></div>`;
    });
    $("cadeia").innerHTML = html;
    const x = 40 + (m - 1) / (H - 1) * 580; $("cursor").setAttribute("x1", x); $("cursor").setAttribute("x2", x);
  }

  function desenharGrafico() {
    const S = sim.serie, maxY = Math.max(...S.map(s => Math.max(s.imv + s.cart, s.base))) * 1.08 || 1;
    const X = i => 40 + i / (H - 1) * 580, Y = v => 230 - v / maxY * 210;
    const area = (f0, f1) => "M" + S.map((s, i) => `${X(i)},${Y(f1(s))}`).join("L") + "L" + S.slice().reverse().map((s, i) => `${X(H - 1 - i)},${Y(f0(s))}`).join("L") + "Z";
    const lin = f => "M" + S.map((s, i) => `${X(i)},${Y(f(s))}`).join("L");
    $("graf").innerHTML = `
      <path d="${area(s => 0, s => s.cart)}" fill="#009E76" opacity=".75"/>
      <path d="${area(s => s.cart, s => s.cart + s.imv)}" fill="#C99D66" opacity=".85"/>
      <path d="${lin(s => s.base)}" fill="none" stroke="#fff" stroke-width="1.6" stroke-dasharray="5 5" opacity=".8"/>
      ${[0, 24, 48, 72, 96, 119].map(i => `<text x="${X(i)}" y="250" fill="#7E968D" font-size="11" text-anchor="middle">${i === 0 ? "1" : Math.round((i + 1) / 12 * 10) / 10 + "a"}</text>`).join("")}
      <line x1="40" y1="230" x2="620" y2="230" stroke="#1F5545"/>`;
  }

  function tocar() {
    if (tocando) { clearInterval(tocando); tocando = null; $("play").textContent = "▶ Rodar a simulação"; return; }
    if (mes >= H) atualizar(1);
    $("play").textContent = "❚❚ Pausar";
    tocando = setInterval(() => { if (mes >= H) { tocar(); return; } atualizar(mes + 1); }, 90);
  }

  function aplicarPreset(k) {
    const pr = PRESETS[k]; $("modo").value = pr.modo; $("contemp").value = pr.contemp;
    document.querySelectorAll("[data-p]").forEach(b => b.classList.toggle("on", b.dataset.p === k));
    recalcular();
  }

  document.querySelectorAll("[data-p]").forEach(b => b.addEventListener("click", () => aplicarPreset(b.dataset.p)));
  document.querySelectorAll("#simForm input, #simForm select").forEach(el => el.addEventListener("input", () => { document.querySelectorAll("[data-p]").forEach(b => b.classList.remove("on")); recalcular(); }));
  $("play").addEventListener("click", tocar);
  $("mes").addEventListener("input", e => { if (tocando) tocar(); atualizar(+e.target.value); });
  aplicarPreset("planilha"); atualizar(H);
})();
