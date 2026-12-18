(function () {
  var API = "https://c2lz-crm-api.onrender.com/formulario-publico";
  var dlg = document.getElementById("dlgContato");
  var f = document.getElementById("formContato");
  var msg = document.getElementById("msgContato");
  var btn = document.getElementById("enviaContato");
  if (!dlg || !f) return;
  document.getElementById("abrirContato").addEventListener("click", function () {
    msg.textContent = ""; msg.className = "msg"; f.style.display = "";
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  });
  document.getElementById("fecharContato").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(f);
    btn.disabled = true; btn.textContent = "Enviando…"; msg.className = "msg"; msg.textContent = "";
    fetch(API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        website: d.get("website") || "",
        nome: d.get("nome"),
        email: d.get("email"),
        telefone: d.get("telefone"),
        objetivos: [{ tipo: "mensagem_site", descricao: d.get("mensagem"), origem: "Site — Nos conte o que precisa" }],
      }),
    }).then(function (r) {
      if (r.status === 429) throw new Error("Muitas tentativas. Tente novamente em alguns minutos.");
      if (!r.ok) throw new Error("Não foi possível enviar agora. Tente de novo ou escreva para diretoria@c2lz.com.br.");
      f.reset(); f.style.display = "none";
      msg.textContent = "Recebemos sua mensagem! Entraremos em contato em breve.";
    }).catch(function (err) {
      msg.className = "msg erro";
      msg.textContent = err.message === "Failed to fetch" ? "Sem conexão. Tente novamente." : err.message;
    }).finally(function () { btn.disabled = false; btn.textContent = "Enviar"; });
  });
})();
