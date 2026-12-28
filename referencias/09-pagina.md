# A página: o formato do `familia.json`

Um arquivo JSON entra, uma página HTML sai, com árvore radial, mapa, linhas da vida, livro e a lista do que está em aberto. Exemplo pronto e completo: `exemplo/familia.json`.

```bash
python3 ferramentas/montar.py minha-familia/familia.json minha-familia/arvore.html
python3 ferramentas/montar.py minha-familia/familia.json minha-familia/para-a-familia.html --compartilhar
python3 ferramentas/montar.py minha-familia/familia.json --so-conferir
```

O programa **barra erro** (id repetido, lugar que não existe, "provado" sem documento, alguém antepassado de si mesmo) e **avisa** conta impossível, fato fora da vida, página de livro longa demais e imagem sem crédito. Leia os avisos: quase todo aviso é um achado que precisa de outra olhada.

## O esqueleto

```json
{
  "titulo": "Família Montalume Araçari",
  "raiz": "marina",
  "capa": { "titulo": "Os Montalume e os Araçari", "subtitulo": "Uma frase" },
  "pessoas": [],
  "lugares": [],
  "documentos": [],
  "livro": [],
  "descartados": []
}
```

`raiz` é de quem a árvore parte, normalmente quem está conversando com você. A árvore sobe dali pelos campos `pai` e `mae`, sem limite de gerações.

## pessoas

Só `id` e `nome` são obrigatórios. O que não se sabe, deixe de fora: nada de inventar para preencher.

```json
{
  "id": "damiana",
  "nome": "Damiana Araçari",
  "sexo": "F",
  "outros_nomes": ["Damianna Arassary"],
  "foto": "fotos/damiana.jpg",
  "resumo": "Lavadeira e irmã da confraria. Comprou a casa em que criou o filho.",
  "nasc": { "ano": 1872, "texto": "Nasce em Cachoeira.", "lugar": "cachoeira", "docs": ["batismo-1872"] },
  "morte": { "ano": 1941, "texto": "Morre em Cachoeira.", "lugar": "cachoeira", "aprox": false },
  "mae": "luzia",
  "ligacao_mae": {
    "nivel": "provavel",
    "porque": "O livro dos nascidos depois de 1871 tem uma Damiana, filha de Luzia, no mesmo ano e lugar.",
    "contra": "O livro não traz sobrenome.",
    "falta": "A lista de matrícula de 1872, anexada ao inventário do senhor.",
    "docs": []
  },
  "conjuges": ["firmino"],
  "fatos": [
    { "ano": 1895, "texto": "Batiza o filho Firmino.", "lugar": "cachoeira", "docs": ["batismo-1895"] }
  ],
  "duvidas": ["Quem era o pai? Nenhum papel diz."],
  "distante": "Prima de primeiro grau de Sebastião. Não é antepassada."
}
```

- **`ligacao_pai` e `ligacao_mae`** são o coração da página. O `nivel` é um de `provado`, `certo`, `provavel`, `familia`, `pista` (ver [prova](04-prova.md)). `porque` em uma ou duas frases, sem jargão. `contra` e `falta` são o que fazem a página valer: elas mostram a dúvida em vez de escondê-la.
- **`aprox: true`** em `nasc` ou `morte` faz a página escrever "c. 1872".
- **`texto`** de um fato começa pelo verbo e no presente: "Casa com...", "Chega a...", "Perde a terra em...".
- **`vivo: true`** para quem está vivo. O programa também marca sozinho quem não tem óbito e nasceu há menos de 110 anos. Na página aparece só o nome; com `--compartilhar`, nem isso.
- **`distante`** é para parente conhecido que não é antepassado. Ele sai da árvore e vai para a aba "Parentes distantes".
- **`foto`** é um arquivo ao lado do JSON. Vai embutido na página, que continua abrindo sem internet.

## lugares

```json
{ "id": "cachoeira", "nome": "Cachoeira", "lat": -12.60, "lon": -38.96, "nota": "Recôncavo baiano" }
```

`lat` e `lon` em número, sul e oeste com menos. Todo lugar citado em `nasc`, `morte` ou `fatos` precisa estar aqui, senão o programa barra. Os pontos no mapa crescem com o número de pessoas, e a barra de ano mostra a família se espalhando.

## documentos

```json
{
  "id": "batismo-1895",
  "titulo": "Batismo de Firmino, 1895",
  "ano": 1895,
  "onde": "Paróquia de Cachoeira, livro 7, folha 112",
  "lido": "imagem",
  "link": "https://...",
  "imagem": "evidencias/1895_batismo_firmino.jpg",
  "credito": "Arquivo da paróquia",
  "pessoas": ["firmino", "damiana"],
  "transcricao": "baptizei solemnemente a Firmino, de dous mezes, filho natural de Damiana Araçari",
  "explicacao": "\"Filho natural\" quer dizer que os pais não eram casados."
}
```

`lido` diz a força: `imagem`, `transcrição automática`, `só índice` ou `livro`. A transcrição guarda a grafia do papel; a explicação traduz para hoje.

## livro

Uma página por item, na ordem. Toda página tem imagem. Até cerca de 170 palavras por página, senão não cabe.

```json
{
  "titulo": "Um menino de um ano no convés",
  "texto": ["Primeiro parágrafo.", "Segundo."],
  "pessoas": ["pietro", "lucia"],
  "lugares": ["genova", "santos"],
  "imagem": { "documento": "bordo-1899", "legenda": "A lista de bordo" },
  "fontes": ["bordo-1899"]
}
```

A `imagem` pode ser de três jeitos: `{"documento": "id"}` usa a foto daquele papel; `{"src": "fotos/x.jpg", "credito": "..."}` usa um arquivo; e **se você não puser nenhuma**, a página desenha sozinha um mapa daquele trecho, com os lugares e os caminhos de quem aparece ali. Como escrever e onde achar imagem de domínio público: [o livro](10-livro.md).

## descartados

```json
{ "nome": "Manoel Pitomba, de Mariana", "motivo": "Mesmo nome, mas aparece solteiro em 1909, quando o nosso já era casado." }
```

Serve para ninguém refazer a mesma busca daqui a seis meses.

## Antes de entregar

Abra a página e olhe: a árvore com o painel aberto no celular, o mapa com a barra de ano no começo e no fim, as linhas da vida, o livro (inclusive "Imprimir ou salvar em PDF") e a aba "Em aberto". Depois conte à pessoa, em duas linhas, o que mudou desde a última versão.
