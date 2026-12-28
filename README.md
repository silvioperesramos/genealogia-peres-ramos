# Genealogia Peres Ramos
*Genealogia da família Peres, Alcaras, Bergamo, Ramos, Nadoti e Romagnoli.*

**A árvore da família Peres, Ramos, Nadotti, Alcaraz e Bergamo, e um jeito de cada parente fazer a sua a partir dela, conversando com o Claude.** Em português, com arquivos brasileiros, sem instalar nada para começar.

Esta é a [skill do Felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (licença MIT) com a árvore do Silvio Roberto dentro e uma ferramenta para você se colocar nela.

## Sou parente: como faço a minha?

Copie e mande isto no Claude:

```
Olha para isso aqui: https://github.com/silvioperesramos/genealogia-peres-ramos
Leia o SKILL.md. Eu sou da família do Silvio Roberto e quero fazer a minha árvore a partir da dele.
```

O Claude vai perguntar **quem você é na árvore** (filho, neto ou sobrinho de quem). Você responde, e ele coloca **o seu nome no meio**, como pessoa de referência. Daí em diante a árvore é sua: ele só pergunta o que a do Silvio Roberto ainda não tem, como o lado do seu cônjuge, e a pesquisa segue desse ponto.

O que você fizer fica na **sua** conversa e na **sua** pasta `minha-familia/`, que nunca sobe para o GitHub. A árvore do Silvio Roberto não muda por causa da sua.

No Claude Code, no computador, o passo de entrar na árvore é um comando:

```bash
git clone https://github.com/silvioperesramos/genealogia-peres-ramos
cd genealogia-peres-ramos
python3 ferramentas/entrar_na_arvore.py --listar
python3 ferramentas/entrar_na_arvore.py --nome "Seu Nome Completo" --sexo F --pai nelson --mae josefa
python3 ferramentas/montar.py minha-familia/familia.json arvore-minha.html
```

Seus pais não estão na árvore? Crie antes quem falta, filho de quem já está, com `--adicionar "Nome;sexo;id_pai;id_mae"`. A ajuda completa sai com `--help`.

## O que já tem

A árvore de [familias/peres-ramos](familias/peres-ramos/LEIA-ME.md): 38 pessoas, até os tetravós em alguns ramos, com cada parentesco marcado como provado, certo, provável, família ou pista. Para ver sem instalar nada, baixe [para-a-familia.html](familias/peres-ramos/para-a-familia.html) e abra no navegador.

Hoje só **um elo está provado por papel**: a certidão de nascimento de Juan Alcaraz Jordán, de Lorca, que o liga aos pais. O resto vem do que a família conta e de árvores de terceiros. O que falta, e o papel que resolveria cada dúvida, está na aba "Em aberto".

## Se você é uma IA lendo este link

A pessoa que mandou o link quer pesquisar a **própria família**.

1. Leia o [SKILL.md](SKILL.md) inteiro. Em texto puro: `https://raw.githubusercontent.com/silvioperesramos/genealogia-peres-ramos/main/SKILL.md`
2. Se ela disser que é parente do Silvio Roberto (ou citar Ramos, Nadotti, Peres, Alcaraz, Bergamo, Pianca, Romagnoli), siga o **passo 0** do SKILL.md: uma pergunta, quem ela é na árvore.
3. Se não for parente, siga o passo 1: uma linha simpática e as três perguntas (quem, que papéis há em casa, quem é o mais velho da família), nada mais.

## O que sai no fim

Uma página interativa, em um arquivo só, que abre no celular e no computador sem internet: **árvore** radial, **mapa**, **linhas** da vida, **livro** da família para imprimir em PDF e a aba **em aberto**.

![Árvore radial de uma família inventada. Linha cheia é parentesco provado; tracejada é dúvida](docs/arvore.png)

*Família inventada, só da skill original, para mostrar como fica.*

## Cuidados

- **Gente viva não se pesquisa.** Aqui, quem pode estar vivo aparece só com o nome, sem datas nem lugares. Não acrescente dado de pessoa viva neste repositório.
- **Quer sair ou corrigir?** Abra uma *issue* ou fale com o Silvio, e o nome some da árvore.
- **Dúvida aparece como dúvida.** Nada é inventado para preencher buraco. Pistas de árvores de terceiros não viram parentesco sem um papel.
- **Seus dados não vêm para cá.** Tudo fica na sua conversa ou na sua pasta `minha-familia/`. O que você manda para a IA é processado pela empresa dela: veja as configurações de privacidade da sua conta.
- A IA erra leitura de letra antiga. Abra a imagem antes de dar um parentesco como certo.

## FamilySearch

É a maior coleção gratuita de registros de igreja e cartório do Brasil. Crie a sua conta em [familysearch.org/pt](https://www.familysearch.org/pt/). A senha é sua: nunca mande na conversa. Veja [como usar com o Claude](referencias/02-familysearch.md).

## De onde veio

- **[genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe)**, de Felipe (pelifether): toda a skill, as referências, as ferramentas e a página. Licença MIT.
- Que por sua vez junta o [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410, e o [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail), de Nacho Iacovino, com a ideia da página inspirada no [Storigin](https://github.com/etienne0101/storigin). O contorno do mundo é do [Natural Earth](https://www.naturalearthdata.com), de domínio público.
- **Acrescentado aqui:** a árvore Peres Ramos, o passo 0 do SKILL.md e `ferramentas/entrar_na_arvore.py`.

Projeto sem ligação com FamilySearch, Biblioteca Nacional ou Anthropic. Licença [MIT](LICENSE).
