# Publicação e conferência da ficha

## Prévia

- Use o mesmo tema e os componentes da vitrine na prévia. Confirme a página em 390 e 1440 px. Se o layout mudar com a largura, confira também 320 e 412 px.
- Compare o quadro da imagem da abertura e a proporção dos elementos com a ficha de referência. O mockup deve mostrar o livro em perspectiva, com lombada e sombra legíveis. Confira o alt e se a imagem decodifica no navegador.
- Confira o resumo junto ao preço, as proporções da galeria e da ficha técnica, os destaques, os créditos e o trecho. Garanta que os links do menu levem à seção certa. A prova de compra pode conferir o botão visível e o destino sem enviar pedido.
- Use a cor calculada do texto e componha o fundo efetivo. Inclua opacidade, herança e estado ativo do componente na leitura. Para fundos com imagens ou gradientes, confira a área de menor contraste em que o texto aparece.

O script é local e recebe dados já disponíveis.

~~~sh
python3 scripts/conferir_ficha.py ficha ficha-preenchida.html
python3 scripts/conferir_ficha.py contraste '#524a43' '#fcfaf4'
~~~

A verificação de ficha cobre as classes, fotos, dimensões e proporções do modelo. O navegador confirma a cascata do tema, o conteúdo e as mídias publicadas.

## Aplicação na WBuy

1. Use a integração, o executor aprovado ou o painel autenticado da loja, conforme as instruções do ambiente. Siga o limitador compartilhado da loja para leituras e gravações. Restrinja a ação ao produto confirmado.
2. Prepare uma prévia com variação exata de campos. Compare o estado atual com a cópia inicial antes de salvar. Se o produto mudou enquanto a prévia estava aberta, atualize a base e revise o diff.
3. Grave uma vez e releia o resultado. Confira a descrição, o resumo quando alterado e os campos comerciais relevantes. Em resultado incerto, concilie pela leitura do cadastro antes de qualquer nova gravação.
4. Use verificações públicas pontuais de URLs exatas. Aguarde a propagação normal quando a vitrine ainda apresentar a revisão anterior. Se houver motivo para uma nova leitura, respeite a operação e a cadência autorizadas pela loja. Interrompa as operações ao detectar uma restrição de acesso.
5. Guarde a evidência visual e o resultado da releitura. Versione o código da ficha no repositório da loja quando fizer parte do fluxo local. Para voltar, prepare uma nova prévia tendo como base o estado atual e a cópia da revisão anterior.

## Vistoria de legibilidade

1. Separe as descrições dos produtos públicos e as edições que compartilham o mesmo componente. Use uma exportação atual ou o leitor oficial contratado. Reproduza a cascata com o tema efetivo em modo local.
2. Agrupe ocorrências pelo elemento, regra e fundo. Separe o resumo curto do texto da descrição longa. Valide se a cor clara vem de uma regra do tema, de um estilo inline ou de um ancestral com opacidade.
3. Use a cor de texto aprovada no tema e a correção de menor escopo. Edite o CSS compartilhado quando a regra comum for a origem. Edite o cadastro quando a cor incorreta estiver no próprio HTML. Preserve links identificáveis e fundos intencionais.
4. Compare a cobertura antes e depois e anote casos que exigem revisão humana. Confira a correção publicada em poucas fichas representativas dos grupos afetados. [WCAG 2.2 — Contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
