// "VOCÊ" — mapa 3D navegável. Você no centro; cada pilar é um planeta ligado por fios.
// Clique aproxima e abre o painel; "Voltar" (ou Esc) sobe um nível; arrastar gira.
// Three.js vendorizado em /c2lz/vendor (sem CDN). Todos os números do mapa vêm do simulador da HS Consórcios.
import * as THREE from "/c2lz/vendor/three.module.min.js";

const OURO = 0xc99d66, OURO_CLARO = 0xddb985, VERDE = 0x01281e, VERDE_2 = 0x07352a, BRANCO = 0xffffff;
const reduz = matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ------------------------------------------------------------------ conteúdo */
const NOS = [
  { id: "voce", rot: "VOCÊ", nivel: 0, raio: 1.25, pos: [0, 0, 0],
    painel: { eyebrow: "No centro de tudo", titulo: "Você",
      texto: ["Tudo o que a C2LZ faz parte da sua realidade e do que você busca.",
              "<b>Quando você quer se aposentar — e ganhando quanto?</b> É isso que vamos traçar para você."],
      link: { href: "#aposentar", rot: "Responder agora" } } },

  { id: "invest", pai: "voce", rot: "INVESTIMENTOS", raio: .8, pos: [-5.6, 2.9, .6],
    painel: { eyebrow: "Pilar", titulo: "Investimentos",
      texto: ["Olhamos para a carteira com <b>conservadorismo e simplicidade</b>. No fim, o simples sempre vence.",
              "Não precisamos de portfólios cheios de produtos: montamos carteiras que fazem sentido — em que você vê o rendimento e entende o porquê."],
      link: { href: "/c2lz/produtos/investimentos/", rot: "Ver Investimentos" } } },
  { id: "carteira", pai: "invest", rot: "Carteira com sentido", raio: .42,
    painel: { eyebrow: "Investimentos", titulo: "Carteira com sentido",
      texto: ["Cada produto está ali por um motivo ligado ao seu objetivo. Se não faz sentido, não entra."] } },
  { id: "fee", pai: "invest", rot: "Fee based", raio: .42,
    painel: { eyebrow: "Investimentos", titulo: "Sem conflito de interesse",
      texto: ["Modelo <b>fee based</b>: o objetivo é entregar o que você busca. A C2LZ não ganha com a venda de produtos."] } },

  { id: "seguro", pai: "voce", rot: "SEGURO", raio: .8, pos: [5.6, 2.9, -.4],
    painel: { eyebrow: "Pilar", titulo: "Seguro",
      texto: ["Proteção para que o plano continue de pé se algo acontecer — e para facilitar a <b>sucessão</b>.",
              "Seguro de vida é o ponto de partida: dá liquidez à família quando ela mais precisa."],
      link: { href: "/c2lz/produtos/seguros/", rot: "Ver Seguros" } } },
  { id: "vida", pai: "seguro", rot: "Vida", raio: .42,
    painel: { eyebrow: "Seguro", titulo: "Seguro de vida",
      texto: ["Garante recursos para a família manter o padrão de vida e pagar o que precisa ser pago em dinheiro."] } },
  { id: "sucessao", pai: "seguro", rot: "Sucessão", raio: .42,
    painel: { eyebrow: "Seguro", titulo: "Sucessão",
      texto: ["Patrimônio em bens exige caixa para inventário e impostos. O seguro cria essa liquidez sem vender o que a família construiu."] } },

  { id: "imob", pai: "voce", rot: "PATRIMÔNIO IMOBILIÁRIO", raio: .8, pos: [5.4, -3.1, .5],
    painel: { eyebrow: "Pilar · alavancagem patrimonial", titulo: "Patrimônio imobiliário",
      texto: ["A estratégia via <b>consórcio</b>: a carta é contemplada, compra o imóvel, o aluguel ajuda a pagar a próxima carta — e o ciclo se repete.",
              "Clique nas bolinhas ao redor para ver cada passo."],
      stats: [["Carta", "R$ 500 mil"], ["Taxa total (adm. + fundo de reserva)", "23%"], ["Correção da carta", "5% a.a."],
              ["Prazo", "220 meses"], ["Parcela inicial (meia parcela)", "R$ 1.397,73"]],
      nota: "Premissas do simulador da HS Consórcios. Simulação ilustrativa, sem promessa de resultado.",
      link: { href: "/c2lz/produtos/consorcio/", rot: "Simular a estratégia" } } },
  { id: "c1", pai: "imob", rot: "Carta 1", raio: .42,
    painel: { eyebrow: "Passo 1", titulo: "Você começa uma carta",
      texto: ["Uma carta de R$ 500 mil com parcela inicial de R$ 1.397,73. A carta é corrigida a cada 12 meses (5% a.a. no simulador)."] } },
  { id: "i1", pai: "c1", rot: "Imóvel 1", raio: .42,
    painel: { eyebrow: "Passo 2", titulo: "Contemplação e compra",
      texto: ["Contemplada por sorteio ou lance, a carta vira crédito para comprar um imóvel. No lance embutido de 30%, o crédito liberado é 70% da carta atualizada."] } },
  { id: "c2", pai: "i1", rot: "Carta 2", raio: .42,
    painel: { eyebrow: "Passo 3", titulo: "O aluguel paga a próxima carta",
      texto: ["O imóvel gera aluguel. Quando a renda cobre a parcela de uma nova carta, ela começa — sem aumentar o que sai do seu bolso."] } },
  { id: "i2", pai: "c2", rot: "Imóvel 2", raio: .42,
    painel: { eyebrow: "Passo 4", titulo: "E assim sucessivamente",
      texto: ["A nova carta é contemplada, compra outro imóvel, que gera mais aluguel. O patrimônio cresce por camadas."] } },

  { id: "equity", pai: "voce", rot: "EQUITY", raio: .8, pos: [-5.4, -3.1, -.3],
    painel: { eyebrow: "Pilar · o motor", titulo: "Equity",
      texto: ["É o que move tudo: o <b>caixa</b> que você gera e o que ele precisa financiar — seus objetivos de curto, médio e longo prazo."],
      link: { href: "/c2lz/produtos/planejamento-financeiro/", rot: "Ver Planejamento financeiro" } } },
  { id: "caixa", pai: "equity", rot: "Caixa", raio: .4,
    painel: { eyebrow: "Equity", titulo: "Caixa", texto: ["Quanto sobra no fim do mês, e para onde deveria ir. É o ponto de partida do plano."] } },
  { id: "salario", pai: "equity", rot: "Salário", raio: .4,
    painel: { eyebrow: "Equity", titulo: "Salário / renda", texto: ["A renda que sustenta o caixa. Seu salário ou o que sua empresa distribui."] } },
  { id: "curto", pai: "equity", rot: "Curto prazo", raio: .4,
    painel: { eyebrow: "Objetivo", titulo: "Curto prazo", texto: ["O que você quer conquistar nos próximos meses e anos."] } },
  { id: "medio", pai: "equity", rot: "Médio prazo", raio: .4,
    painel: { eyebrow: "Objetivo", titulo: "Médio prazo", texto: ["Projetos de médio horizonte: imóvel, empresa, educação dos filhos."] } },
  { id: "longo", pai: "equity", rot: "Longo prazo", raio: .4,
    painel: { eyebrow: "Objetivo", titulo: "Longo prazo",
      texto: ["Aposentadoria e sucessão. <b>Quando você quer se aposentar — e ganhando quanto?</b>"],
      link: { href: "#aposentar", rot: "Responder agora" } } },
];

/* ------------------------------------------------------------------ montagem */
const raiz = document.getElementById("voce3d");
if (raiz) iniciar(raiz);

function iniciar(raiz) {
  const palco = raiz.querySelector(".v3-palco");
  const painelEl = raiz.querySelector(".v3-painel");
  const voltarBtn = raiz.querySelector(".v3-voltar");
  const trilha = raiz.querySelector(".v3-trilha");
  const lista = raiz.querySelector(".v3-topicos");

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  palco.prepend(renderer.domElement);
  const cena = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(42, 1, 0.1, 200);

  const porId = {}; NOS.forEach(n => { porId[n.id] = n; n.filhos = []; });
  NOS.forEach(n => { if (n.pai) porId[n.pai].filhos.push(n); });

  // posição dos filhos: anel ao redor do pai (ou cadeia, no imobiliário)
  NOS.forEach(n => {
    if (n.pos) return;
    const p = porId[n.pai];
    const irmaos = p.filhos, i = irmaos.indexOf(n);
    const cadeia = ["c1", "i1", "c2", "i2"].includes(n.id);
    if (cadeia) { // arco abaixo do planeta: Carta 1 → Imóvel 1 → Carta 2 → Imóvel 2
      const k = ["c1", "i1", "c2", "i2"].indexOf(n.id), a = (195 + k * 35) * Math.PI / 180, R = 3.5;
      n.pos = [porId.imob.pos[0] + Math.cos(a) * R, porId.imob.pos[1] + Math.sin(a) * R, porId.imob.pos[2] + (k % 2 ? -0.6 : 0.6)];
      return;
    }
    const pv = new THREE.Vector3(...p.pos);
    const dirBase = Math.atan2(pv.y, pv.x);
    const total = irmaos.length, abertura = Math.min(Math.PI * 1.25, 0.62 * total);
    const ang = dirBase + (total === 1 ? 0 : -abertura / 2 + (abertura * i) / (total - 1));
    const R = 3.0;
    n.pos = [pv.x + Math.cos(ang) * R, pv.y + Math.sin(ang) * R, pv.z + ((i % 2) ? 0.7 : -0.7)];
  });

  // estrelas
  { const g = new THREE.BufferGeometry(), a = new Float32Array(700 * 3);
    for (let i = 0; i < 700; i++) { a[i*3] = (Math.random()-.5)*90; a[i*3+1] = (Math.random()-.5)*60; a[i*3+2] = -10 - Math.random()*40; }
    g.setAttribute("position", new THREE.BufferAttribute(a, 3));
    cena.add(new THREE.Points(g, new THREE.PointsMaterial({ color: OURO, size: .07, transparent: true, opacity: .45 }))); }

  // textura de brilho
  const brilhoTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d");
    const g = x.createRadialGradient(64,64,0,64,64,64); g.addColorStop(0,"rgba(221,185,133,.9)"); g.addColorStop(.35,"rgba(201,157,102,.28)"); g.addColorStop(1,"rgba(201,157,102,0)");
    x.fillStyle = g; x.fillRect(0,0,128,128); return new THREE.CanvasTexture(c); })();

  const grupoNos = new THREE.Group(); cena.add(grupoNos);
  NOS.forEach((n, idx) => {
    const g = new THREE.Group(); g.position.set(...n.pos);
    const centro = n.id === "voce";
    const cor = centro ? BRANCO : OURO;
    const solida = new THREE.Mesh(new THREE.SphereGeometry(n.raio * .94, 24, 18),
      new THREE.MeshBasicMaterial({ color: centro ? 0x0c4033 : VERDE_2, transparent: true, opacity: .92 }));
    const malha = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.IcosahedronGeometry(n.raio, 2)),
      new THREE.LineBasicMaterial({ color: cor, transparent: true, opacity: centro ? .95 : .8 }));
    const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: centro ? .9 : .6 }));
    brilho.scale.setScalar(n.raio * 5.2);
    const hit = new THREE.Mesh(new THREE.SphereGeometry(n.raio * 1.5, 8, 6), new THREE.MeshBasicMaterial({ visible: false }));
    hit.userData.no = n;
    g.add(solida, malha, brilho, hit);
    n.obj = g; n.malha = malha; n.solida = solida; n.brilho = brilho; n.hit = hit;
    n.fase = idx * 0.7; n.apar = reduz ? 1 : 0; n.atraso = (n.nivel === 0 ? 0 : (n.pai === "voce" ? .6 + idx * .08 : 1.2 + idx * .05));
    grupoNos.add(g);

    const lbl = document.createElement("button");
    lbl.type = "button"; lbl.className = "v3-lbl" + (centro ? " centro" : n.pai === "voce" ? " n1" : " n2");
    lbl.textContent = n.rot; lbl.addEventListener("click", e => { e.stopPropagation(); focar(n); });
    palco.appendChild(lbl); n.lbl = lbl;
  });

  // fios
  NOS.forEach(n => {
    if (!n.pai) return;
    const a = new THREE.Vector3(...porId[n.pai].pos), b = new THREE.Vector3(...n.pos);
    const meio = a.clone().add(b).multiplyScalar(.5); meio.z += 1.2; meio.y += (a.y - b.y) * .08;
    const curva = new THREE.CatmullRomCurve3([a, meio, b]);
    const tubo = new THREE.TubeGeometry(curva, 48, .018, 6, false);
    const mat = new THREE.MeshBasicMaterial({ color: OURO, transparent: true, opacity: .55 });
    const m = new THREE.Mesh(tubo, mat); n.fio = m; n.curva = curva; n.fioTotal = tubo.index.count;
    m.geometry.setDrawRange(0, reduz ? n.fioTotal : 0);
    const faisca = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .9 }));
    faisca.scale.setScalar(.5); n.faisca = faisca; cena.add(m, faisca);
  });

  /* ------------------------------------------------------------ navegação */
  const alvo = new THREE.Vector3(), alvoSuave = new THREE.Vector3();
  let dist = 19, distSuave = 19, theta = 0, phi = 0.0, thetaSuave = 0, phiSuave = 0;
  let foco = null; // nó em foco (null = visão geral)
  let painelAberto = 0, painelSuave = 0;

  function caminho(n) { const c = []; while (n) { c.unshift(n); n = n.pai ? porId[n.pai] : null; } return c; }
  function focar(n) {
    foco = n.id === "voce" ? null : n;
    const p = new THREE.Vector3(...n.pos);
    alvo.copy(n.id === "voce" ? new THREE.Vector3(0, 0, 0) : p);
    const profundidade = n.nivel === 0 ? 0 : caminho(n).length - 1;
    dist = n.id === "voce" ? 19 : profundidade === 1 ? 10.5 : 8.2;
    painelAberto = 1;
    abrirPainel(n); atualizarTrilha();
  }
  function voltar() {
    if (!foco) { painelAberto = 0; painelEl.classList.remove("aberto"); atualizarTrilha(); return; }
    const pai = foco.pai ? porId[foco.pai] : null;
    if (!pai || pai.id === "voce") { foco = null; alvo.set(0, 0, 0); dist = 19; painelAberto = 0; painelEl.classList.remove("aberto"); }
    else focar(pai);
    atualizarTrilha();
  }
  voltarBtn.addEventListener("click", voltar);
  addEventListener("keydown", e => { if (e.key === "Escape" && raiz.matches(":hover, :focus-within")) voltar(); });

  function visivel(n) { // regra: raiz e 1º nível sempre; filhos só no caminho do foco
    if (n.nivel === 0 || n.pai === "voce") return true;
    if (!foco) return false;
    const c = caminho(foco).map(x => x.id); return c.includes(n.pai) || n.id === foco.id;
  }

  function abrirPainel(n) {
    const p = n.painel; let h = `<button class="v3-fechar" aria-label="Fechar painel">×</button>
      <p class="v3-eyebrow">${p.eyebrow || ""}</p><h3>${p.titulo}</h3>`;
    (p.texto || []).forEach(t => h += `<p>${t}</p>`);
    if (p.stats) h += `<dl class="v3-stats">${p.stats.map(s => `<div><dt>${s[0]}</dt><dd>${s[1]}</dd></div>`).join("")}</dl>`;
    if (p.nota) h += `<p class="v3-nota">${p.nota}</p>`;
    if (n.filhos.length) h += `<p class="v3-dica">Explore: ${n.filhos.map(f => `<a href="#" data-id="${f.id}">${f.rot}</a>`).join(" · ")}</p>`;
    if (p.link) h += `<a class="btn primario v3-cta" href="${p.link.href}">${p.link.rot}</a>`;
    painelEl.innerHTML = h; painelEl.classList.add("aberto");
    painelEl.querySelector(".v3-fechar").onclick = () => { painelAberto = 0; painelEl.classList.remove("aberto"); };
    painelEl.querySelectorAll("[data-id]").forEach(a => a.onclick = e => { e.preventDefault(); focar(porId[a.dataset.id]); });
  }
  function atualizarTrilha() {
    const c = foco ? caminho(foco) : [porId.voce];
    trilha.innerHTML = c.map((n, i) => `<button type="button" data-id="${n.id}"${i === c.length - 1 ? ' aria-current="true"' : ""}>${n.rot}</button>`).join("<span>›</span>");
    trilha.querySelectorAll("button").forEach(b => b.onclick = () => { const n = porId[b.dataset.id]; if (n.id === "voce") { foco = null; alvo.set(0,0,0); dist = 19; painelAberto = 0; painelEl.classList.remove("aberto"); atualizarTrilha(); } else focar(n); });
    voltarBtn.disabled = !foco && !painelEl.classList.contains("aberto");
  }
  // lista de tópicos (acessível e útil no celular)
  lista.innerHTML = NOS.filter(n => n.pai === "voce").map(n => `<button type="button" data-id="${n.id}">${n.rot}</button>`).join("");
  lista.querySelectorAll("button").forEach(b => b.onclick = () => focar(porId[b.dataset.id]));
  atualizarTrilha();

  // arrastar para girar; clique em planeta
  let arrastando = false, moveu = 0, px = 0, py = 0;
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  renderer.domElement.addEventListener("pointerdown", e => { arrastando = true; moveu = 0; px = e.clientX; py = e.clientY; renderer.domElement.setPointerCapture(e.pointerId); });
  renderer.domElement.addEventListener("pointermove", e => {
    if (!arrastando) return; const dx = e.clientX - px, dy = e.clientY - py; px = e.clientX; py = e.clientY; moveu += Math.abs(dx) + Math.abs(dy);
    theta -= dx * .005; phi = Math.max(-.7, Math.min(.7, phi + dy * .004));
  });
  renderer.domElement.addEventListener("pointerup", e => {
    arrastando = false; if (moveu > 6) return;
    const r = renderer.domElement.getBoundingClientRect(); ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, cam);
    const hits = ray.intersectObjects(NOS.filter(visivel).map(n => n.hit)); if (hits.length) focar(hits[0].object.userData.no);
  });

  /* ------------------------------------------------------------ loop */
  let w = 0, h = 0, ativo = true;
  function medir() {
    const r = palco.getBoundingClientRect(); w = Math.max(320, r.width); h = Math.max(380, r.height);
    renderer.setSize(w, h, false); renderer.domElement.style.width = w + "px"; renderer.domElement.style.height = h + "px";
    cam.aspect = w / h; cam.updateProjectionMatrix();
  }
  new ResizeObserver(medir).observe(palco); medir();
  new IntersectionObserver(es => { ativo = es[0].isIntersecting; }, { threshold: 0 }).observe(raiz);

  const v = new THREE.Vector3(), relogio = new THREE.Clock(); let t0 = 0;
  function quadro() {
    requestAnimationFrame(quadro); if (!ativo) return;
    const dt = Math.min(relogio.getDelta(), .05); t0 += dt;
    const k = 1 - Math.pow(.0025, dt);
    alvoSuave.lerp(alvo, k); distSuave += (dist - distSuave) * k; painelSuave += (painelAberto - painelSuave) * k;
    if (!arrastando && !reduz && !foco) theta += dt * .035;
    thetaSuave += (theta - thetaSuave) * k; phiSuave += (phi - phiSuave) * k;
    cam.position.set(
      alvoSuave.x + distSuave * Math.sin(thetaSuave) * Math.cos(phiSuave),
      alvoSuave.y + distSuave * Math.sin(phiSuave),
      alvoSuave.z + distSuave * Math.cos(thetaSuave) * Math.cos(phiSuave));
    cam.lookAt(alvoSuave);
    // abre espaço para o painel: desloca a cena (lado, no desktop; para cima, no celular)
    const desk = w > 820;
    cam.setViewOffset(w, h, desk ? painelSuave * 190 : 0, desk ? 0 : painelSuave * h * .22, w, h);

    NOS.forEach(n => {
      const vis = visivel(n), alvoOp = vis ? (foco && !caminho(foco).includes(n) && n.pai === "voce" && n.nivel !== 0 ? .35 : 1) : 0;
      if (!reduz) n.apar = Math.min(1, n.apar + (t0 > n.atraso ? dt * 1.6 : 0)); else n.apar = 1;
      n.op = (n.op ?? 0) + (alvoOp * n.apar - (n.op ?? 0)) * Math.min(1, dt * 7);
      const bob = reduz ? 0 : Math.sin(t0 * .8 + n.fase) * .08;
      n.obj.position.set(n.pos[0], n.pos[1] + bob, n.pos[2]);
      n.obj.scale.setScalar(.4 + .6 * n.op); n.obj.visible = n.op > .02;
      n.malha.rotation.y += dt * (n.nivel === 0 ? .35 : .22); n.malha.rotation.x += dt * .08;
      n.malha.material.opacity = (n.nivel === 0 ? .95 : .8) * n.op; n.solida.material.opacity = .92 * n.op;
      n.brilho.material.opacity = (n.nivel === 0 ? .9 : .6) * n.op * (foco === n ? 1.4 : 1);
      // rótulo
      v.set(...n.pos).project(cam);
      const sx = (v.x * .5 + .5) * w, sy = (-v.y * .5 + .5) * h;
      const topo = n.raio * 1.25 * (h / (2 * Math.tan(cam.fov * Math.PI / 360) * cam.position.distanceTo(n.obj.position)));
      n.lbl.style.transform = `translate(${sx}px, ${sy + topo + 4}px) translateX(-50%)`;
      n.lbl.style.opacity = n.op > .08 && v.z < 1 ? Math.min(1, n.op * 1.2) : 0;
      n.lbl.style.pointerEvents = n.op > .5 ? "auto" : "none";
      n.lbl.classList.toggle("ativo", foco === n || (!foco && n.nivel === 0 && painelAberto));
      if (n.fio) {
        const pr = Math.min(1, Math.max(0, n.op * 1.1));
        n.fio.geometry.setDrawRange(0, Math.floor(n.fioTotal * pr / 3) * 3); n.fio.visible = pr > .02; n.fio.material.opacity = .55 * pr;
        const s = (t0 * .22 + n.fase) % 1; n.curva.getPoint(s, v); n.faisca.position.copy(v);
        n.faisca.visible = pr > .6 && !reduz; n.faisca.material.opacity = .9 * pr;
      }
    });
    renderer.render(cena, cam);
  }
  quadro();
}
