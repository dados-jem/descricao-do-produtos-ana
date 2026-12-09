---
name: descricao-do-produtos-ana
description: Cria, corrige e valida a descrição de uma ficha de produto, especialmente livros em lojas WBuy. Use para alinhar a ficha ao padrão publicado, preparar o resumo junto ao preço, escolher o mockup da seção Sobre, organizar fotos, ficha técnica, destaques e créditos, ou corrigir a legibilidade de descrições existentes. Inclui revisão em celular e desktop e conferência da publicação quando autorizada.
license: MIT
metadata:
  version: "1.0.0"
---

# Descrição do produtos Ana

Leve um livro do cadastro editorial à ficha conferida na loja. Use o padrão visual da coleção e as informações verificadas da edição.

## Verifique a referência e o cadastro

1. Abra a URL exata do produto e uma ficha aprovada da mesma coleção ou família no mesmo tema. Compare no celular e no desktop. Inspecione separadamente o resumo junto ao preço, a imagem de **Sobre**, a faixa de fotos, a imagem da ficha técnica e os destaques.
2. Confirme título, autoria, ilustração, tradução, edição, ISBN, páginas, medidas, acabamento e indicação de leitura nas fontes editoriais disponíveis. Use só os dados e as mídias da edição. Quando faltar uma informação, peça a fonte ou mantenha a lacuna.
3. Releia o cadastro pelo executor autorizado da loja. Identifique produto, código, SKU, slug e os campos exatos a editar. Guarde uma cópia do HTML e do resumo vigentes para comparação e recuperação.

## Monte ou corrija a ficha

- **Resumo junto ao preço.** Escreva uma sinopse editorial curta sobre o livro. Na ficha WBuy que usa o campo Características para esse trecho, preencha esse campo após confirmar o vínculo com a página. Confira o resumo de busca separadamente.
- **Sobre.** Em geral, use três parágrafos curtos sobre a história, a ilustração e a edição. Use um mockup da própria edição com o livro em pé, visto de três quartos na diagonal, em torno de 45°, com lombada, volume e sombra visíveis. Siga o ângulo da ficha aprovada e deixe a sombra inteira dentro do quadro. Prefira WebP com fundo transparente quando o mockup estiver disponível nesse formato. Olhe esse bloco na página publicada mesmo quando a capa da galeria de compra já estiver correta.
- **Fotos e características físicas.** No modelo desta skill, a faixa tem três imagens em 3:2. A ficha técnica tem um detalhe do miolo em 4:5 e três linhas para páginas, dimensões e acabamento. Registre o ISBN na apresentação quando essa for a convenção da ficha aprovada.
- **Leitura e destaques.** Inclua apenas as indicações etárias registradas para a edição. Quando a referência tiver quatro destaques, use imagens distintas em 4:5 e legendas que expliquem o que cada imagem mostra.
- **Trecho e créditos.** Use um trecho autorizado e fiel à edição. Registre nome e papel de autora, ilustradora ou tradutora conforme a fonte. Inclua vídeo quando o produto tiver um material aprovado e o tema oferecer um bloco próprio.
- **Legibilidade.** Aplique a cor de texto da referência sobre o fundo correspondente. Meça a cor calculada e o fundo efetivo em parágrafos, listas, tabelas e legendas. Use no mínimo 4,5:1 para texto comum e 3:1 para texto grande, conforme a WCAG. Se o pedido for só de cor ou só de uma imagem, limite o diff a esse ponto. [WCAG 2.2 — Contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

Use o [modelo HTML](resources/modelo-wbuy.html) quando o tema já oferece os componentes correspondentes. Adapte os componentes ao contrato observado na loja. Mantenha os blocos habilitados necessários para a edição. A revisão de uma ficha existente parte do HTML publicado e preserva os demais blocos e dados comerciais.

## Valide e publique

1. Confira o diff e visualize o resultado primeiro no celular. Verifique o enquadramento de cada mídia, quebras de linha, contraste e largura. Preserve as dimensões de reserva das imagens e o carregamento adiado das mídias abaixo da primeira tela.
2. Use os passos de [publicação e conferência](resources/publicacao-e-qa.md). O verificador local confere o HTML do modelo em modo somente leitura. O cálculo de contraste recebe as cores já medidas na página.
3. Quando a publicação estiver autorizada, aplique a prévia pelo mecanismo da loja e releia o alvo. Aguarde a propagação e confira o mesmo URL público em celular e desktop. Compare com a referência e registre o que efetivamente apareceu.
4. Entregue o link público da ficha e uma evidência curta da mudança.

## Exemplos de uso

- **“A imagem em Sobre está chapada.”** Abra a seção Sobre da referência, confirme o mockup em perspectiva da edição, troque esse ativo e confira a abertura publicada no celular e no desktop.
- **“O texto está claro demais em algumas fichas.”** Use o inventário oficial e o tema para localizar as ocorrências, prove o contraste abaixo do limite e corrija apenas as cores afetadas. Faça a análise em lote localmente e use a vitrine para verificações pontuais.
- **“Crie a descrição deste livro e publique.”** Valide as informações, monte a ficha pelo modelo compatível com o tema, aproveite os ativos editoriais, revise a prévia e releia a ficha publicada.

## Erros que a conferência evita

- Julgar o visual só pelas medidas. Abra a imagem carregada e compare perspectiva, sombra, enquadramento e assunto das fotos.
- Confundir o topo de compra com o bloco Sobre. Confira os dois lugares de forma independente.
- Tratar uma resposta de salvamento como prova pública. Relacione a releitura do cadastro com a versão visível na vitrine.
- Usar a descrição de outro livro como fonte de dados. Use a referência de layout e confirme o conteúdo na edição-alvo.
