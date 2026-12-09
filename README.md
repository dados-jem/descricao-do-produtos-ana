# Descrição do produtos Ana

Skill inspirada no trabalho da Ana com as fichas de livros da Editora João & Maria. Ela orienta a montagem e a revisão do resumo, do mockup em perspectiva na seção Sobre, da galeria, dos dados técnicos, dos destaques e dos créditos. Também cobre correções de contraste e a conferência da página publicada.

## Instalação

No Codex, peça ao instalador de skills para usar o diretório [descricao-do-produtos-ana](skills/descricao-do-produtos-ana/SKILL.md) deste repositório.

~~~text
$skill-installer https://github.com/dados-jem/descricao-do-produtos-ana/tree/main/skills/descricao-do-produtos-ana
~~~

Para usar no repositório de um projeto, copie a pasta inteira skills/descricao-do-produtos-ana para .agents/skills/. A instalação mantém o modelo, as instruções e o verificador juntos.

## Uso

~~~text
$descricao-do-produtos-ana
Revise esta ficha de livro. Use outra ficha aprovada da coleção como referência e confira se o mockup na seção Sobre está em perspectiva. Aponte o que precisa mudar.
~~~

Para publicar, indique a página e autorize o ajuste. A operação usa a integração ou o painel configurado no seu ambiente. O verificador da skill funciona com Python 3 e arquivos locais.

[Skill](skills/descricao-do-produtos-ana/SKILL.md) · [Modelo WBuy](skills/descricao-do-produtos-ana/resources/modelo-wbuy.html) · [Publicação e conferência](skills/descricao-do-produtos-ana/resources/publicacao-e-qa.md)
