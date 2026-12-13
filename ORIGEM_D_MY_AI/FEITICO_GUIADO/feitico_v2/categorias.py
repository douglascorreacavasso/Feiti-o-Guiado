# -*- coding: utf-8 -*-
"""Categorias com id fixo, rótulo que pode mudar e mescla com prévia e migração numerada REVERSÍVEL.
dados/categorias.json guarda: categorias (id, rotulo, fundo/velocidade padrão), apelidos (id antigo → id novo) e as migrações.
Os roteiros .md e o catálogo continuam usando o RÓTULO; a migração reescreve só a linha 'categoria:' e o campo do catálogo,
guardando o valor antigo de cada arquivo para desfazer. Claude, 01/12/2026."""
from __future__ import annotations
import glob
import json
import os
import re
import shutil
import time
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.dirname(AQUI)
ARQ = os.path.join(PROG, "dados", "categorias.json")


def slug(rotulo):
    t = unicodedata.normalize("NFD", rotulo or "").encode("ascii", "ignore").decode().lower()
    return "cat." + (re.sub(r"[^a-z0-9]+", "_", t).strip("_") or "sem")


def _ler(arq):
    try:
        with open(arq, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _gravar(d, arq):
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    tmp = arq + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, arq)


def carregar(rotulos_iniciais=(), arq=None):
    """Lê (ou cria) o cadastro. Id é criado UMA vez a partir do rótulo e nunca muda."""
    arq = arq or ARQ
    d = _ler(arq) or {"versao": 1, "categorias": [], "apelidos": {}, "migracoes": []}
    ids = {c["id"] for c in d["categorias"]}
    for r in rotulos_iniciais:
        i = slug(r)
        if i not in ids and i not in d["apelidos"]:
            d["categorias"].append({"id": i, "rotulo": r, "fundo_padrao": None, "velocidade_padrao": None})
            ids.add(i)
    if not os.path.exists(arq):
        _gravar(d, arq)
    return d


def renomear(id_, rotulo, arq=None, pasta_roteiros=None, catalogo=None):
    """Troca SÓ o rótulo (o id fica). Atualiza roteiros e catálogo como uma migração reversível de rótulo."""
    d = carregar(arq=arq)
    c = next((x for x in d["categorias"] if x["id"] == id_), None)
    if not c or not (rotulo or "").strip():
        raise ValueError("categoria ou rótulo inválido")
    antigo = c["rotulo"]
    if antigo == rotulo.strip():
        return d
    return _migrar(d, arq or ARQ, [antigo], rotulo.strip(), "renomear", pasta_roteiros, catalogo, apos=lambda dd: c.update(rotulo=rotulo.strip()), id_ref=id_)


def previa_mesclar(id_origem, id_destino, arq=None, pasta_roteiros=None, catalogo=None):
    d = carregar(arq=arq)
    o = next((x for x in d["categorias"] if x["id"] == id_origem), None)
    t = next((x for x in d["categorias"] if x["id"] == id_destino), None)
    if not o or not t or id_origem == id_destino:
        raise ValueError("escolha duas categorias diferentes")
    return {"origem": o["rotulo"], "destino": t["rotulo"], **_afetados([o["rotulo"]], pasta_roteiros, catalogo)}


def mesclar(id_origem, id_destino, arq=None, pasta_roteiros=None, catalogo=None):
    d = carregar(arq=arq)
    o = next((x for x in d["categorias"] if x["id"] == id_origem), None)
    t = next((x for x in d["categorias"] if x["id"] == id_destino), None)
    if not o or not t or id_origem == id_destino:
        raise ValueError("escolha duas categorias diferentes")

    def apos(dd):
        dd["categorias"] = [x for x in dd["categorias"] if x["id"] != id_origem]
        dd["apelidos"][id_origem] = id_destino             # o id antigo vira apelido do novo
    return _migrar(d, arq or ARQ, [o["rotulo"]], t["rotulo"], "mesclar", pasta_roteiros, catalogo, apos=apos, id_ref=id_origem,
                   guarda_categoria=dict(o))


def _arquivos_roteiros(pasta):
    return sorted(f for f in glob.glob(os.path.join(pasta, "*.md")) if not os.path.basename(f).startswith("_")) if pasta else []


def _linha_categoria(texto):
    m = re.search(r"^categoria:[ \t]*(.*)$", texto, re.M)
    return m


def _afetados(rotulos, pasta, catalogo):
    arqs = []
    for f in _arquivos_roteiros(pasta):
        t = open(f, encoding="utf-8", newline="").read()
        m = _linha_categoria(t.partition("\n---")[0] + "\n")
        if m and m.group(1).strip() in rotulos:
            arqs.append(os.path.basename(f))
    cat = []
    if catalogo and os.path.exists(catalogo):
        try:
            cat = [c["id"] for c in json.load(open(catalogo, encoding="utf-8")) if c.get("categoria") in rotulos]
        except (OSError, ValueError):
            pass
    return {"roteiros": len(arqs), "audios": len(cat), "exemplos": arqs[:8]}


def _migrar(d, arq, rotulos_antigos, rotulo_novo, tipo, pasta, catalogo, apos, id_ref, guarda_categoria=None):
    alterados = []
    for f in _arquivos_roteiros(pasta):
        t = open(f, encoding="utf-8", newline="").read()
        cab, sep, resto = t.partition("\n---")
        m = _linha_categoria(cab + "\n")
        if m and m.group(1).strip() in rotulos_antigos:
            novo_cab = re.sub(r"^categoria:[ \t]*.*$", "categoria: " + rotulo_novo, cab, count=1, flags=re.M)
            alterados.append({"arquivo": f, "antes": m.group(1).strip()})
            tmp = f + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="") as fh:
                fh.write(novo_cab + sep + resto)
            os.replace(tmp, f)
    cat_ids = []
    if catalogo and os.path.exists(catalogo):
        itens = json.load(open(catalogo, encoding="utf-8"))
        for c in itens:
            if c.get("categoria") in rotulos_antigos:
                cat_ids.append({"id": c["id"], "antes": c["categoria"]}); c["categoria"] = rotulo_novo
        if cat_ids:
            tmp = catalogo + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(itens, fh, ensure_ascii=False, indent=1)
            os.replace(tmp, catalogo)
    d["versao"] += 1
    mig = {"numero": len(d["migracoes"]) + 1, "tipo": tipo, "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "id_ref": id_ref,
           "rotulos_antes": rotulos_antigos, "rotulo_depois": rotulo_novo, "roteiros": alterados, "catalogo": cat_ids, "desfeita": False,
           "categoria_removida": guarda_categoria}
    apos(d)
    d["migracoes"].append(mig)
    _gravar(d, arq)
    return d


def desfazer(numero, arq=None, catalogo=None):
    """Desfaz a migração `numero` (só a última não desfeita pode ser desfeita, para não embaralhar). Devolve o cadastro."""
    arq = arq or ARQ
    d = carregar(arq=arq)
    pend = [m for m in d["migracoes"] if not m["desfeita"]]
    mig = next((m for m in d["migracoes"] if m["numero"] == numero), None)
    if not mig or mig["desfeita"]:
        raise ValueError("migração inexistente ou já desfeita")
    if pend[-1]["numero"] != numero:
        raise ValueError("desfaça primeiro a mais recente (%d)" % pend[-1]["numero"])
    for r in mig["roteiros"]:
        t = open(r["arquivo"], encoding="utf-8", newline="").read()
        cab, sep, resto = t.partition("\n---")
        novo_cab = re.sub(r"^categoria:[ \t]*.*$", "categoria: " + r["antes"], cab, count=1, flags=re.M)
        tmp = r["arquivo"] + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="") as fh:
            fh.write(novo_cab + sep + resto)
        os.replace(tmp, r["arquivo"])
    if mig["catalogo"] and catalogo and os.path.exists(catalogo):
        itens = json.load(open(catalogo, encoding="utf-8"))
        por = {c["id"]: c["antes"] for c in mig["catalogo"]}
        for c in itens:
            if c["id"] in por:
                c["categoria"] = por[c["id"]]
        tmp = catalogo + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(itens, fh, ensure_ascii=False, indent=1)
        os.replace(tmp, catalogo)
    if mig["tipo"] == "mesclar":
        d["apelidos"].pop(mig["id_ref"], None)
        d["categorias"].append(mig["categoria_removida"])
    elif mig["tipo"] == "renomear":
        c = next(x for x in d["categorias"] if x["id"] == mig["id_ref"])
        c["rotulo"] = mig["rotulos_antes"][0]
    mig["desfeita"] = True
    d["versao"] += 1
    _gravar(d, arq)
    return d


def definir_padrao(id_, fundo=None, velocidade=None, arq=None):
    arq = arq or ARQ
    d = carregar(arq=arq)
    c = next((x for x in d["categorias"] if x["id"] == id_), None)
    if not c:
        raise ValueError("categoria inexistente")
    c["fundo_padrao"] = fundo or None
    if velocidade not in (None, ""):
        v = int(velocidade)
        if not 60 <= v <= 200:
            raise ValueError("velocidade de 60 a 200")
        c["velocidade_padrao"] = v
    _gravar(d, arq)
    return d
