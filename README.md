# Genealogia Peres Ramos
Genealogia da família Peres, Alcaras, Bergamo, Ramos, Nadoti e Romagnoli
**Monte a árvore genealógica da sua família conversando com o Claude.** Em português, com arquivos brasileiros, sem instalar nada para começar.

Copie e mande isto no Claude:

```
Olha para isso aqui: https://github.com/silvioperesramos/genealogia-peres-ramos
Leia o SKILL.md e faz comigo a árvore genealógica da minha família, o mais para trás que der.
Começa me fazendo as 3 perguntas.
```

Ele pergunta, você responde do jeito que lembrar. Vale "acho que era do interior de Minas". Vale foto de certidão.

![Árvore radial de uma família inventada. Linha cheia é parentesco provado; tracejada é dúvida](docs/arvore.png)

*Família inventada, só para mostrar como fica.*

---

## Se você é uma IA lendo este link

A pessoa que mandou o link quer pesquisar a **própria família**.

1. Leia o [SKILL.md](SKILL.md) inteiro. Em texto puro: `https://raw.githubusercontent.com/pelifether/genealogia-skill-do-felipe/main/SKILL.md`
2. Sua primeira resposta é uma linha simpática e estas três perguntas, nada mais:
   - **Quem?** Nome dos pais e avós (com o sobrenome de solteira das avós) e a cidade de cada um, mesmo que seja "acho que". Bisavós também, se souber.
   - **Que papéis há em casa?** Certidão, passaporte, carteira de trabalho, santinho de missa, foto com algo escrito atrás. Pode mandar foto.
   - **Quem é a pessoa mais velha da família com quem dá para conversar,** e que histórias se repetem na família?
3. Depois das respostas, siga o SKILL.md. Ele diz o que ler em cada hora.

---

## O que sai no fim

Uma página interativa, em um arquivo só, que abre no celular e no computador sem internet:

- **Árvore** radial, sem limite de gerações. Toque em alguém e veja a linha do tempo, os papéis e por que se acredita naquele parentesco.
- **Mapa** desenhado à mão, com o caminho de cada antepassado, e uma barra de ano para ver a família se espalhar.
- **Linhas** da vida, que se juntam onde nasce cada filho.
- **Livro** da família, com imagem em toda página, pronto para imprimir em PDF.
- **Em aberto**: tudo o que ainda é dúvida, com o papel que resolveria cada uma.

![Mapa em estilo antigo, com os caminhos da família entre a Europa e o Brasil](docs/mapa.png)

## Onde usar

| Onde | O que dá para fazer |
|---|---|
| Claude no celular ou no site | Conversa, leitura de foto de documento, perguntas para a tia, pesquisa na internet e a página da árvore |
| Claude Code, no computador | Tudo isso, e os arquivos ficam guardados na sua pasta |

Para instalar como skill no Claude Code:

```bash
git clone https://github.com/pelifether/genealogia-skill-do-felipe ~/.claude/skills/genealogia-skill-do-felipe
```

Depois é só dizer "vamos fazer a árvore da minha família".

## FamilySearch

É a maior coleção gratuita de registros de igreja e cartório do Brasil. Crie a sua conta em [familysearch.org/pt](https://www.familysearch.org/pt/). A senha é sua: nunca mande na conversa. O Claude explica como usar a conta junto com ele, e os limites que o site impõe, em [referencias/02-familysearch.md](referencias/02-familysearch.md).

## Cuidados

- **Gente viva não se pesquisa.** Na página aparece só o nome, e a versão para compartilhar tira até o nome.
- **Dúvida aparece como dúvida.** Nada é inventado para preencher buraco.
- **Seus dados não vêm para cá.** Tudo fica na sua conversa ou na sua pasta `minha-familia/`. O que você manda para a IA é processado pela empresa dela: veja as configurações de privacidade da sua conta.
- A IA erra leitura de letra antiga. Abra a imagem antes de dar um parentesco como certo.

## De onde veio

Esta skill junta o pedido original do Felipe com o melhor de dois projetos abertos (licença MIT):

- [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410: os caminhos de pesquisa em arquivo brasileiro, os níveis de prova, a lista de fontes, o contorno do mapa e as ferramentas de nomes e grafias.
- [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail), de Nacho Iacovino: a entrevista, o controle para "não achei", a leitura às cegas e o diário de buscas.

A ideia da página foi inspirada no [Storigin](https://github.com/etienne0101/storigin). O código da página é próprio. O contorno do mundo é do [Natural Earth](https://www.naturalearthdata.com), de domínio público.

Projeto sem ligação com FamilySearch, Biblioteca Nacional ou Anthropic. Licença [MIT](LICENSE).
