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

## O que já tem — atualização de 30/12/2026

A [base pública da família](familias/peres-ramos/LEIA-ME.md) reúne **62 pessoas e 80 referências de documentação/pesquisa**. A base privada contém 76 pessoas; 14 registros de novos colaterais sem falecimento ou idade histórica suficientemente demonstrados não foram publicados. Dados das pessoas que podem estar vivas já presentes no repositório foram mantidos somente como nome e parentesco no JSON, sem datas, localidades ou notas. A página compartilhável anonimiza esses nomes.

- [Dados genealógicos (familia.json)](familias/peres-ramos/familia.json).
- [Página para a família (para-a-familia.html)](familias/peres-ramos/para-a-familia.html). Baixe e abra no navegador.
- Três fotografias históricas/memoriais incluídas para revisão antes de publicar: certidão de Lorca e lápides de João e Agostina. Outras capturas e fotografias familiares ficam no acervo privado.

A certidão de Lorca identifica os pais de Juan Alcaraz Jordán. A lápide de João dá o óbito em 1974 e um mês de nascimento divergente; a lápide de Agostina Perez Martinez informa 1906–1973. Rosa Martinez Corrêa (1930–1998), na mesma placa, foi confirmada como irmã de Walter; os pais de Rosa ainda não foram estabelecidos. O ramo italiano Bergamo tem perfis e catálogos; o ramo português Martins–Costa agora possui sete assentos originais de 1848–1903, incluindo o casamento de António e Bárbara em Arcas em 1876 e o dos pais de António em Amendoeira em 1848. Não confunda perfis colaborativos com certidões.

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


### Pesquisa portuguesa — 30/12/2026

Triagem visual parcial de 30/12/2026: Meles, volume 1803–1859, imagens 22–56 (c. 1816–1829; 35 imagens no total, incluindo a imagem 44 já consultada). As imagens 47–48 aparentam duplicação; 41–42 e partes de outras folhas estão muito deterioradas ou contêm notas administrativas. Não localizado batismo seguramente atribuível a Francisco António ou Valentina Rosa. Alguns Francisco, incluindo Francisco Xavier, aparecem com filiação legítima, sem correspondência com a pista de Perpétua. Em Amendoeira, permanece a triagem anterior: volume 1771–1826, imagens 122–130 (c. 1821–1825), e volume 1827–1860, imagens 3–9 (c. 1827–1832). A imagem 131 foi aberta, mas o visualizador exibiu “Sem pré-visualização disponível”; não foi examinada. As imagens manchadas ou de difícil leitura exigem releitura. Esta triagem não exclui pessoas nem datas.

Nova rodada em 30/12/2026: identificados livros de óbitos catalogados em Ala (1794–1859, 1861–1865, 1862–1880, 1881–1882, 1883–1892) e Amendoeira (1770–1852, 1853–1859 e volumes posteriores). A descrição oficial indexada do livro de Meles de 1898 (PT/ADBGC/PRQ/MCD01/003/00015, 7 ficheiros) confirma a classificação sob Ala. O Digitarq ficou em carregamento e devolveu HTTP 429; a coleção alternativa do FamilySearch exigiu verificação humana. Buscas nominais públicas não revelaram correspondência segura. Nenhuma imagem nova foi efetivamente lida nesta rodada; a cobertura da edição anterior permanece. Nenhuma filiação ou óbito novo confirmado.

Priorizar os óbitos em Ala a partir de 1848, especialmente 1862–1880, depois 1881–1892 e volumes anuais, verificando se os atos são de Meles. Conferir os óbitos de Amendoeira (1770–1852, 1853–1859 e posteriores) para Perpétua/Maria de Nazária, e buscar outros filhos do casal em Meles, imagens 101–116 (após o batismo de José Manoel; verificar a cronologia), e Amendoeira, volume 1848–1868. Usar a coleção alternativa do FamilySearch se acessível. Em Meles, prosseguir pelas imagens 21 e anteriores (especialmente 1803–1816) e 57 e seguintes, até antes de 1848; reler folhas deterioradas. Em Amendoeira, retomar pela imagem 121 e anteriores, e 131–133 do primeiro volume assim que o visualizador disponibilizar as imagens; rever 3–9 e seguir da 10 no segundo volume. Buscar Francisco (sem sobrenome ou António), filho de Perpétua ou de pais incógnitos; Valentina, Roza/Rosa ou Valentina Roza, filha de Maria de Nazária ou de pai incógnito. Considerar igualmente os óbitos do casal e das possíveis mães, e os batismos e casamentos de outros filhos, para confrontar a filiação. O intervalo inicial é hipótese de trabalho, não idade documentada.

