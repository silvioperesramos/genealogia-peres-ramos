# Genealogia Peres Ramos
*Genealogia da família Peres, Alcaras, Bergamo, Ramos, Nadoti e Romagnoli.*

Este projeto reúne a pesquisa da família Peres Ramos e permite que cada parente monte sua própria árvore aproveitando o que já foi pesquisado. A base é a [skill do Felipe](https://github.com/pelifether/genealogia-skill-do-felipe), de licença MIT, adaptada por Silvio Roberto.

## Sou parente: como faço a minha?

Copie e envie ao ChatGPT ou ao Claude:

```
Acesse https://github.com/silvioperesramos/genealogia-peres-ramos
Leia integralmente o arquivo SKILL.md. Sou parente de Silvio Roberto Peres Ramos e quero construir minha própria árvore genealógica a partir da dele, aproveitando os dados, documentos e fontes já existentes.
```

A IA vai perguntar como você se liga a essa árvore. Quando você indicar seus pais, avós ou outro parentesco conhecido, ela pode colocar você como referência e pesquisar os ramos ainda não cobertos. Os dados novos devem ficar na sua conversa ou em `minha-familia/`, não neste repositório público. A árvore original não é alterada por esse processo.

No Claude Code ou em outro agente com terminal:

```bash
git clone https://github.com/silvioperesramos/genealogia-peres-ramos
cd genealogia-peres-ramos
python3 ferramentas/entrar_na_arvore.py --listar
python3 ferramentas/entrar_na_arvore.py --nome "Seu Nome Completo" --sexo F --pai nelson --mae josefa
python3 ferramentas/montar.py minha-familia/familia.json arvore-minha.html
```

Se seus pais não estiverem cadastrados, adicione-os primeiro com `--adicionar "Nome;sexo;id_pai;id_mae"`. Consulte `--help`.

## O que já tem — atualização de 28/12/2026

A [base pública da família](familias/peres-ramos/LEIA-ME.md) reúne **62 pessoas e 67 referências de documentação/pesquisa**. A base privada contém 76 pessoas; 14 registros de novos colaterais sem falecimento ou idade histórica suficientemente demonstrados não foram publicados. Dados das pessoas que podem estar vivas já presentes no repositório foram mantidos somente como nome e parentesco no JSON, sem datas, localidades ou notas. A página compartilhável anonimiza esses nomes.

- [Dados genealógicos (familia.json)](familias/peres-ramos/familia.json).
- [Página para a família (para-a-familia.html)](familias/peres-ramos/para-a-familia.html). Baixe e abra no navegador.
- Três fotografias históricas/memoriais incluídas para revisão antes de publicar: certidão de Lorca e lápides de João e Agostina. Outras capturas e fotografias familiares ficam no acervo privado.

A certidão de Lorca identifica os pais de Juan Alcaraz Jordán. A lápide de João dá o óbito em 1974 e um mês de nascimento divergente; a lápide de Agostina Perez Martinez informa 1906–1973. Rosa Martinez Corrêa (1930–1998), na mesma placa, foi confirmada como irmã de Walter; os pais de Rosa ainda não foram estabelecidos. O ramo italiano Bergamo tem perfis e catálogos; o ramo português Martins–Costa agora possui três assentos originais de 1877, 1902 e 1903, com quatro novos pentavós. Não confunda perfis colaborativos com certidões.

## Se você é uma IA lendo este link

1. Leia todo o [SKILL.md](SKILL.md), também disponível em https://raw.githubusercontent.com/silvioperesramos/genealogia-peres-ramos/main/SKILL.md.
2. Se a pessoa afirma pertencer à família, siga o passo 0: identifique de quem é parente na árvore.
3. Leia a base **familias/peres-ramos/familia.json**, respeite os níveis dos vínculos e dê continuidade à pesquisa somente dos ramos necessários.
4. Se a pessoa não é parente, siga o passo 1.

## Visualização e atualização

A página pública apresenta árvore circular, lugares, cronologia, documentação, livro e questões em aberto. Para gerar novamente a página usando o modelo original do projeto, a partir da raiz do repositório:

```bash
python3 ferramentas/montar.py familias/peres-ramos/familia.json --so-conferir
python3 ferramentas/montar.py familias/peres-ramos/familia.json familias/peres-ramos/para-a-familia.html --compartilhar
```

![Exemplo da skill original, família fictícia](docs/arvore.png)

## Cuidados

- Pessoas vivas não são objeto de pesquisa neste projeto. Não publique novas informações pessoais, nem imagens que as identifiquem.
- Trate possíveis parentes como hipóteses e registre a prova necessária.
- Para correções ou remoções, fale com Silvio ou abra uma issue, sem expor dados privados.
- Seus dados ficam na sua conversa ou pasta privada; confira as opções de privacidade da ferramenta de IA.
- Confira a imagem original antes de tratar a leitura de um documento como definitiva.
- Não forneça senhas; crie e acesse sua conta do [FamilySearch](https://www.familysearch.org/pt/) diretamente.

## Créditos

- [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe), Felipe (pelifether), licença MIT.
- A skill combina o [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil) (jotage0410) e o [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail) (Nacho Iacovino), com inspiração de interface de [Storigin](https://github.com/etienne0101/storigin). O mapa do modelo original utiliza dados Natural Earth de domínio público.
- Adaptação: árvore Peres Ramos, passo 0 do SKILL.md e ferramentas de entrada na árvore.

Projeto independente, sem ligação com FamilySearch, Biblioteca Nacional ou Anthropic. Licença [MIT](LICENSE).
