# Site da Legacy Pilates: nova versão (modelo para a Esque Agência)

Criado em 16/12/2026. Protótipo em HTML, CSS e JS puros, sem biblioteca e sem servidor. Parte da
primeira versão (legacypilates.vercel.app) e do site atual (legacypilatesclassico.com) e mantém a
identidade dos dois: fonte Brother 1816, tinta quase preta, ocre Legacy, marfim, grão sutil e a
primeira tela com o vídeo em silhueta. As seções claras (cor de papel) vêm do flyer dos planos e
dão respiro nas partes de informação.

É um modelo de referência: textos, estrutura e visual para a equipe levar ao site definitivo.
Nada daqui está no ar.

## Como ver
Descompacte a pasta e abra `index.html` por um servidor local (abrindo o arquivo direto, o vídeo e
alguns recursos podem não carregar). Exemplo, de dentro da pasta:

    python3 -m http.server 8000

e acesse `http://localhost:8000`. Qualquer servidor estático serve (Live Server do VS Code, etc.).

## Menu e páginas
| Aba | Arquivo | O que tem |
|---|---|---|
| Início | `index.html` | Primeira tela da v1 com o botão de WhatsApp ("O primeiro passo para uma vida leve..."), números, manifesto "leve vida", atalhos para as abas, pra quem é o Pilates, as duas unidades, a foto do Reformer da v1 |
| Nosso legado | `legado.html` | Conteúdo do site atual (manifesto e princípios), 10 anos, história do Espaço Leve Vida, diferenciais, aparelhos nas medidas originais, unidades Águas Claras e Park Way com fotos, endereço e mapa |
| Planos | `planos.html` | Particular, plano de saúde e Wellhub/TotalPass (exclusivo Park Way, só Mat Pilates); grade com os 10 convênios |
| Corpo clínico | `corpo-clinico.html` | Carol com foto, por que fisioterapeutas, equipe (Carol e Ana Beatriz), pra quem é o Pilates (0 a 120 anos) e os cinco ganhos de uma aula |
| Avaliação | `avaliacao.html` | O que é a avaliação (dois olhares), como funciona em 4 passos, modalidades individual, dupla e grupo |

Em todas as páginas: botão "Agendar avaliação" no topo, WhatsApp flutuante e, no fim, a chamada
"Leve a vida mais leve. Comece pela avaliação." com o **formulário de pré-cadastro**.

## Formulário de pré-cadastro
Campos: nome, WhatsApp, unidade, forma de atendimento (particular, plano, Wellhub, TotalPass), qual
plano (aparece só se escolher plano de saúde), melhor período, o que traz a pessoa, consentimento.
Hoje ele **não grava em lugar nenhum**: mostra a confirmação e oferece "Enviar pelo WhatsApp" com os
dados já escritos. Para ligar ao CRM, a agência preenche `data-destino` no `<form>` (em `montar.py`)
com o endereço que recebe um POST em JSON. Antes de ir ao ar, falta a página de política de
privacidade (LGPD) linkada no consentimento.

## Como editar
Cabeçalho, chamada final, formulário e rodapé estão uma vez só, em `montar.py`. O miolo de cada
página está em `fonte/`. Mexeu? Rodar `python3 montar.py`, que regera os cinco `.html` da raiz.
No miolo, `{{WA:mensagem}}` vira link de WhatsApp com a mensagem pronta.

## A confirmar com a Carol antes de ir ao ar
1. **WhatsApp:** decidido em 16/12: fica **(61) 99173-6126** (flyer dos planos e perfil no OS), e a
   unidade do Park Way continua no site.
2. **Prédio de Águas Claras:** usei "Atlantis Trade Center" (primeira versão). O flyer escreve
   "Atlants" e uma conversa de 09/12 citou "centro médico Albany".
3. **Fotos por unidade:** supus que as fotos com vista para prédios são de Águas Claras e a de teto
   de madeira (com o logo na parede) é do Park Way. Confirmar, e confirmar que são fotos reais das
   unidades, não ilustrações.
4. **História:** "10 anos", o começo como Espaço Leve Vida e a passagem para Legacy. Se houver anos,
   a linha do tempo de `legado.html` pode ganhar datas.
5. **Carol:** cargo ("fisioterapeuta à frente da Legacy"), formação e CREFITO. A primeira versão a
   chamava de "instrutora-chefe".
6. **Equipe:** a seção "Quem cuida de você." voltou em 18/12 com a Carol e a Ana Beatriz Cacais (Bia).
   Faltam os CREFITOs e as demais fisioterapeutas. Para incluir mais alguém, copiar um
   `<figure class="retrato">` em `fonte/corpo-clinico.html`. Fotos antigas em `guardado/fotos-antigas/`.
7. **Logos dos convênios:** hoje são monogramas. Trocar pelos logos oficiais (arquivo e permissão de
   uso); basta pôr um `<img>` dentro de cada `.convenio__logo`.
8. **Promessas de saúde:** "do zero aos 120 anos", "neurodesenvolvimento motor" e "energia
   realinhada" vieram do briefing. Vale a fisioterapeuta validar o texto.
9. **Valor da avaliação:** de propósito, o site não mostra preço; o WhatsApp responde.

## Arquivos
- `assets/`: fonte, logos (marfim, ocre, tinta e o ícone do Reformer), vídeo e pôster da primeira
  tela, foto do Reformer, retrato da Carol (os dois da primeira versão) e `fotos/` com as seis
  imagens enviadas em 16/12 (`flyer-planos.jpg` é só referência, não aparece no site).
- `estilo.css`, `site.js`: o visual e o comportamento, comuns a todas as páginas.
- `guardado/`: seções tiradas do site que vão voltar depois. Não aparecem em nenhuma página; cada
  arquivo diz no topo o que é, por que saiu, o que falta e onde colar de volta.
