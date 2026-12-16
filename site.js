/* Legacy · Pilates Clássico — comportamento do site.
   Sem bibliotecas. Tudo funciona sem JS (links e conteúdo); o JS só refina. */
(function(){
  "use strict";
  var WHATS = "5561991736126";

  /* Cabeçalho sólido depois do início da rolagem */
  var topo = document.querySelector(".topo");
  function atualizaTopo(){ if(topo) topo.classList.toggle("solido", window.scrollY > 40); }
  atualizaTopo();
  window.addEventListener("scroll", atualizaTopo, { passive:true });

  /* Menu no celular */
  var botaoMenu = document.querySelector(".abre-menu");
  if(botaoMenu){
    botaoMenu.addEventListener("click", function(){
      var aberto = document.body.classList.toggle("menu-aberto");
      botaoMenu.setAttribute("aria-expanded", aberto ? "true" : "false");
    });
    document.querySelectorAll(".navegacao a").forEach(function(a){
      a.addEventListener("click", function(){
        document.body.classList.remove("menu-aberto");
        botaoMenu.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function(e){
      if(e.key === "Escape" && document.body.classList.contains("menu-aberto")){
        document.body.classList.remove("menu-aberto");
        botaoMenu.setAttribute("aria-expanded", "false");
        botaoMenu.focus();
      }
    });
  }

  /* Revelar ao rolar */
  var itens = document.querySelectorAll(".rv");
  if("IntersectionObserver" in window){
    var obs = new IntersectionObserver(function(entradas){
      entradas.forEach(function(en){
        if(en.isIntersecting){ en.target.classList.add("visivel"); obs.unobserve(en.target); }
      });
    }, { rootMargin:"0px 0px -8% 0px", threshold:.08 });
    itens.forEach(function(el){ obs.observe(el); });
  } else {
    itens.forEach(function(el){ el.classList.add("visivel"); });
  }

  /* Vídeo do herói: respeita quem pede menos movimento */
  var video = document.querySelector(".heroi__video");
  if(video && window.matchMedia("(prefers-reduced-motion: reduce)").matches){
    video.removeAttribute("autoplay"); video.pause();
  }

  /* Pré-cadastro
     data-destino no <form> (em montar.py) aponta para o FormSubmit, que manda cada pré-cadastro
     para o email da recepção (levevidarecepcao@gmail.com), com cópia para os
     emails de data-copia (legacypilatesmkt@gmail.com). Sem destino, o formulário só mostra a
     confirmação e oferece seguir pelo WhatsApp com os dados já escritos. */
  var form = document.querySelector(".form form");
  if(!form) return;
  var caixa = form.closest(".form");

  function marcaErro(campo, msg){
    var el = form.querySelector('[name="' + campo + '"]');
    var aviso = form.querySelector('[data-erro="' + campo + '"]');
    if(el && el.setAttribute) el.setAttribute("aria-invalid", msg ? "true" : "false");
    if(aviso) aviso.textContent = msg || "";
  }
  function soDigitos(s){ return (s || "").replace(/\D/g, ""); }

  var tel = form.querySelector('[name="whatsapp"]');
  if(tel){
    tel.addEventListener("input", function(){
      var d = soDigitos(tel.value).slice(0, 11), f = d;
      if(d.length > 2) f = "(" + d.slice(0,2) + ") " + d.slice(2);
      if(d.length > 7) f = "(" + d.slice(0,2) + ") " + d.slice(2, d.length - 4) + "-" + d.slice(-4);
      tel.value = f;
    });
  }

  /* Campo do plano de saúde aparece só quando a pessoa escolhe "Plano de saúde" */
  var planoBox = form.querySelector("[data-plano]");
  function atualizaPlano(){
    var v = (form.querySelector('[name="pagamento"]:checked') || {}).value;
    if(planoBox) planoBox.hidden = v !== "Plano de saúde";
  }
  form.querySelectorAll('[name="pagamento"]').forEach(function(r){ r.addEventListener("change", atualizaPlano); });
  atualizaPlano();

  form.addEventListener("submit", function(e){
    e.preventDefault();
    var dados = {
      nome: form.nome.value.trim(),
      whatsapp: form.whatsapp.value.trim(),
      unidade: form.unidade.value,
      pagamento: (form.querySelector('[name="pagamento"]:checked') || {}).value || "",
      plano: form.plano ? form.plano.value : "",
      objetivo: form.objetivo.value.trim(),
      periodo: form.periodo.value,
      consentimento: form.consentimento.checked
    };
    var ok = true;
    marcaErro("nome", dados.nome.length < 3 ? "Diga como podemos te chamar." : ""); if(dados.nome.length < 3) ok = false;
    var dig = soDigitos(dados.whatsapp);
    marcaErro("whatsapp", dig.length < 10 ? "Informe um WhatsApp com DDD." : ""); if(dig.length < 10) ok = false;
    marcaErro("unidade", !dados.unidade ? "Escolha uma unidade." : ""); if(!dados.unidade) ok = false;
    marcaErro("consentimento", !dados.consentimento ? "Precisamos do seu consentimento para entrar em contato." : ""); if(!dados.consentimento) ok = false;
    if(!ok){ var inv = form.querySelector('[aria-invalid="true"]'); if(inv) inv.focus(); return; }

    var linhas = [
      "Olá! Fiz meu pré-cadastro no site da Legacy e quero agendar minha avaliação.",
      "Nome: " + dados.nome,
      "Unidade: " + dados.unidade
    ];
    if(dados.pagamento) linhas.push("Forma de atendimento: " + dados.pagamento + (dados.plano ? " (" + dados.plano + ")" : ""));
    if(dados.periodo) linhas.push("Melhor período: " + dados.periodo);
    if(dados.objetivo) linhas.push("O que me traz: " + dados.objetivo);
    var linkWhats = "https://wa.me/" + WHATS + "?text=" + encodeURIComponent(linhas.join("\n"));
    var seguir = caixa.querySelector("[data-seguir-whats]");
    if(seguir) seguir.href = linkWhats;
    var nomeOk = caixa.querySelector("[data-nome]");
    if(nomeOk) nomeOk.textContent = dados.nome.split(" ")[0];

    var destino = form.getAttribute("data-destino");
    if(destino){
      /* Envia por email (FormSubmit) com os campos já em português, num formato fácil de ler */
      var email = {
        "_subject": "Novo pré-cadastro no site: " + dados.nome,
        "_template": "table",
        "_captcha": "false",
        "Nome": dados.nome,
        "WhatsApp": dados.whatsapp,
        "Unidade": dados.unidade,
        "Forma de atendimento": (dados.pagamento || "Não informou") + (dados.plano ? " (" + dados.plano + ")" : ""),
        "Melhor período": dados.periodo || "Qualquer um",
        "O que traz à Legacy": dados.objetivo || "Não informou",
        "Autorizou contato pelo WhatsApp": dados.consentimento ? "Sim" : "Não",
        "Chamar no WhatsApp": "https://wa.me/55" + soDigitos(dados.whatsapp)
      };
      /* data-copia no <form>: outros emails que recebem cópia (separados por vírgula) */
      var copia = form.getAttribute("data-copia");
      if(copia) email._cc = copia;
      fetch(destino, { method:"POST", headers:{ "Content-Type":"application/json", "Accept":"application/json" }, body:JSON.stringify(email) })
        .catch(function(){ /* a confirmação aparece mesmo assim; o WhatsApp é o plano B */ });
    }
    caixa.classList.add("enviado");
    var titulo = caixa.querySelector(".form__ok h3");
    if(titulo){ titulo.setAttribute("tabindex", "-1"); titulo.focus(); }
  });
})();
