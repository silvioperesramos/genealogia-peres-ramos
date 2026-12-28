#!/usr/bin/env python3
"""Diário da pesquisa: o que já foi procurado, e o que cada página dizia.

Evita busca repetida e "não achei" que não vale nada. Adaptado do log.py do
paper-trail, de Nacho Iacovino (MIT).

  python3 ferramentas/diario.py ja "Ouro Preto" 1885
  python3 ferramentas/diario.py busca "Ouro Preto" batismos 1880-1890 \
      --leu "índice, letra P" --quem "Manuel Pitomba" --achou nada \
      --controle "Rita Sapucaieira, que eu sabia que estava ali"
  python3 ferramentas/diario.py pagina "Batismos, livro 4" 34 "Batismo de Rita, filha de ..."

Grava em minha-familia/diario/, a partir da pasta em que você está. "Nada" só é
aceito com --controle: um nome que você sabe que está naquela fonte e que
apareceu do mesmo jeito de buscar. Se nem ele aparece, a busca é que não presta.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

PASTA = Path("minha-familia/diario")
ZERO = {"nada", "não achei", "nao achei", "nenhum", "nenhuma", "zero", "0", "não", "nao"}


def grava(nome, linha):
    PASTA.mkdir(parents=True, exist_ok=True)
    with open(PASTA / f"{nome}.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"dia": datetime.date.today().isoformat(), **linha}, ensure_ascii=False) + "\n")
    print("anotado")


def linhas(nome):
    f = PASTA / f"{nome}.jsonl"
    return [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()] if f.exists() else []


def cobre(anos, ano):
    n = [int(x) for x in re.findall(r"\d{4}", anos)]
    return bool(n) and min(n) <= ano <= max(n)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="o", required=True)
    a = s.add_parser("busca", help="anota uma busca que terminou")
    a.add_argument("lugar")
    a.add_argument("tipo", help="batismos, casamentos, inventários, jornal...")
    a.add_argument("anos")
    a.add_argument("--leu", required=True, help="o que foi lido mesmo, e o que ficou de fora")
    a.add_argument("--quem", required=True)
    a.add_argument("--achou", required=True)
    a.add_argument("--controle", help="nome que você sabia que estava ali e a mesma busca achou")
    a = s.add_parser("pagina", help="anota o que uma página diz")
    a.add_argument("livro")
    a.add_argument("numero")
    a.add_argument("texto")
    a = s.add_parser("ja", help="o que já foi procurado e lido")
    a.add_argument("lugar")
    a.add_argument("ano", nargs="?", type=int)
    o = p.parse_args(argv)
    if o.o == "busca":
        if o.achou.strip().lower() in ZERO and not (o.controle or "").strip():
            sys.exit('"Nada" precisa de --controle: um nome que está nessa fonte e que a mesma busca achou.\n'
                     'O controle também falhou? Então anote --achou "a busca não funciona aqui".')
        grava("buscas", {k: getattr(o, k) for k in ("lugar", "tipo", "anos", "leu", "quem", "achou", "controle")})
    elif o.o == "pagina":
        if not o.texto.strip():
            sys.exit("Diga o que a página traz, mesmo que não sirva para nada.")
        grava("paginas", {"livro": o.livro, "numero": o.numero, "texto": o.texto})
    else:
        q = o.lugar.lower()
        b = [x for x in linhas("buscas") if q in x["lugar"].lower() and (not o.ano or cobre(x["anos"], o.ano))]
        g = [x for x in linhas("paginas") if q in (x["livro"] + " " + x["texto"]).lower()]
        print(f"{len(b)} buscas, {len(g)} páginas")
        for x in b:
            print(f"- {x['dia']} {x['lugar']}, {x['tipo']} {x['anos']}, {x['quem']}: {x['achou']}"
                  f" (leu: {x['leu']}; controle: {x['controle'] or 'sem'})")
        for x in g:
            print(f"- {x['dia']} {x['livro']}, p. {x['numero']}: {x['texto']}")


if __name__ == "__main__":
    main()
