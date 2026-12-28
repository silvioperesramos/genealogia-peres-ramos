#!/usr/bin/env python3
"""Coloca uma pessoa na árvore da família Peres Ramos e a faz pessoa de referência.

Exemplos:
  python3 ferramentas/entrar_na_arvore.py --listar
  python3 ferramentas/entrar_na_arvore.py --nome "Maria Silva Ramos" --sexo F --pai nelson --mae josefa
  # seu pai não está na árvore? crie antes (filho de quem já está):
  python3 ferramentas/entrar_na_arvore.py --adicionar "Pedro da Silva Ramos;M;nelson;josefa" \\
      --nome "Maria Silva Ramos" --sexo F --pai pedro-da-silva-ramos
O resultado vai para minha-familia/familia.json (pasta que nunca vai para o GitHub).
"""
import argparse, json, os, re, shutil, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ORIGEM = os.path.join(RAIZ, "familias", "peres-ramos", "familia.json")
DESTINO = os.path.join(RAIZ, "minha-familia", "familia.json")


def slug(nome):
    n = unicodedata.normalize("NFD", nome)
    n = "".join(c for c in n if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def pessoa_nova(D, nome, sexo, pai, mae, nivel, porque):
    ids = {p["id"] for p in D["pessoas"]}
    pid, k = slug(nome), 2
    base = pid
    while pid in ids:
        pid, k = f"{base}-{k}", k + 1
    for ref in (pai, mae):
        if ref and ref not in ids:
            sys.exit(f"Não achei '{ref}' na árvore. Rode com --listar para ver os ids.")
    p = {"id": pid, "nome": nome, "sexo": sexo or "M", "vivo": True}
    for campo, ref in (("pai", pai), ("mae", mae)):
        if ref:
            p[campo] = ref
            p["ligacao_" + campo] = {"nivel": nivel, "porque": porque}
            if nivel != "certo":
                p["ligacao_" + campo]["falta"] = "Certidão de nascimento dessa pessoa em inteiro teor, que cita os pais."
    D["pessoas"].append(p)
    return pid


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--listar", action="store_true", help="mostra os ids e nomes da árvore")
    ap.add_argument("--nome", help="seu nome completo")
    ap.add_argument("--sexo", choices=["M", "F"], help="M ou F")
    ap.add_argument("--pai", help="id do seu pai na árvore")
    ap.add_argument("--mae", help="id da sua mãe na árvore")
    ap.add_argument("--adicionar", action="append", default=[],
                    help='pessoa intermediária: "Nome;sexo;id_do_pai;id_da_mae" (pode repetir)')
    ap.add_argument("--arquivo", default=DESTINO, help="onde guardar (padrão: minha-familia/familia.json)")
    a = ap.parse_args()

    if not os.path.exists(a.arquivo):
        os.makedirs(os.path.dirname(a.arquivo), exist_ok=True)
        ev = os.path.join(os.path.dirname(ORIGEM), "evidencias")
        shutil.copy(ORIGEM, a.arquivo)
        if os.path.isdir(ev):
            shutil.copytree(ev, os.path.join(os.path.dirname(a.arquivo), "evidencias"), dirs_exist_ok=True)
    D = json.load(open(a.arquivo, encoding="utf-8"))

    if a.listar:
        for p in D["pessoas"]:
            print(f'{p["id"]:28} {p["nome"]}')
        return
    if not (a.nome and (a.pai or a.mae)):
        sys.exit("Faltou --nome e --pai/--mae. Use --listar para ver quem já está na árvore.")

    for item in a.adicionar:
        partes = [x.strip() for x in item.split(";")] + ["", "", "", ""]
        nome, sexo, pai, mae = partes[0], partes[1] or "M", partes[2] or None, partes[3] or None
        pid = pessoa_nova(D, nome, sexo, pai, mae, "familia", "Informado por quem entrou na árvore. Nenhum papel lido.")
        print("Criado:", pid)
    pid = pessoa_nova(D, a.nome, a.sexo, a.pai, a.mae, "certo", "A própria pessoa conta quem são os pais.")
    D["raiz"] = pid
    D["titulo"] = f"Família de {a.nome}"
    D.setdefault("capa", {})["titulo"] = D["titulo"]
    D["capa"]["subtitulo"] = "Começou da árvore da família Peres Ramos"
    json.dump(D, open(a.arquivo, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Pronto: {a.nome} agora é a pessoa de referência em {a.arquivo}")
    print("Confira com:  python3 ferramentas/montar.py", os.path.relpath(a.arquivo, RAIZ), "--so-conferir")


if __name__ == "__main__":
    main()
