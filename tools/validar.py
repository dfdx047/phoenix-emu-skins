#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 DFD (dfdx047)

"""Valida index.json e os zips com as mesmas regras do app."""
import json, re, struct, sys, zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ID = re.compile(r"^[a-z0-9_]{3,40}$")
ARQ = re.compile(r"^[A-Za-z0-9_\-]{1,40}\.(png|json)$")
CHAVES = {"botao", "pilula", "dpad"}
erros = []

def erro(msg): erros.append(msg)

indice = json.loads((RAIZ / "index.json").read_text(encoding="utf-8"))
ids = set()
for e in indice.get("skins", []):
    sid = e.get("id", "")
    if not ID.match(sid): erro("id invalido: " + sid); continue
    if sid in ids: erro("id repetido: " + sid)
    ids.add(sid)
    if e.get("zip") != "skins/" + sid + ".zip": erro(sid + ": 'zip' deve ser skins/" + sid + ".zip"); continue
    z = RAIZ / e["zip"]
    if not z.is_file(): erro(sid + ": zip nao existe"); continue
    if z.stat().st_size > 6 * 1024 * 1024: erro(sid + ": zip maior que 6 MB")
    with zipfile.ZipFile(z) as zf:
        nomes = [n for n in zf.namelist() if not n.endswith("/")]
        if len(nomes) > 16: erro(sid + ": mais de 16 arquivos")
        for n in nomes:
            if not ARQ.match(n): erro(sid + ": arquivo nao permitido: " + n)
        if "skin.json" not in nomes: erro(sid + ": sem skin.json"); continue
        j = json.loads(zf.read("skin.json"))
        if j.get("id") != sid: erro(sid + ": id do skin.json diferente")
        if j.get("versao", 1) != e.get("versao", 1): erro(sid + ": versao do skin.json diferente do index")
        imagens = j.get("imagens") or {}
        if not imagens: erro(sid + ": sem imagens")
        for chave, par in imagens.items():
            if chave not in CHAVES: erro(sid + ": chave desconhecida: " + chave)
            if not par.get("normal"): erro(sid + ": " + chave + " sem 'normal'")
            for arq in (par.get("normal"), par.get("pressionado")):
                if not arq: continue
                if arq not in nomes: erro(sid + ": falta " + arq); continue
                d = zf.read(arq)
                if d[:8] != b"\x89PNG\r\n\x1a\n": erro(sid + ": " + arq + " nao e PNG"); continue
                w, h = struct.unpack(">II", d[16:24])
                if not (1 <= w <= 1024 and 1 <= h <= 1024): erro(sid + ": " + arq + " fora de 1024 px")

if erros:
    print("\n".join("ERRO: " + e for e in erros)); sys.exit(1)
print("TUDO OK")
