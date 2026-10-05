# Phoenix Emu - Skins

Skins de controles da comunidade para o [Phoenix Emu](https://github.com/dfdx047/PhoenixEmu).
Community controller skins for Phoenix Emu.

No app: **Controles > Baixar skins** / In the app: **Controls > Download skins**.

## Formato / Format

Um `.zip` (ate 6 MB, ate 16 arquivos, sem pastas) com:

- `skin.json`
- imagens `.png` com fundo transparente (ate 1024 x 1024 px)

```json
{
  "id": "meu_pack",
  "nome": "Meu Pack",
  "autor": "seu_nome",
  "versao": 1,
  "cor_rotulo": "#FFFFFF",
  "rotulos": true,
  "imagens": {
    "botao":  { "normal": "botao.png",  "pressionado": "botao_p.png" },
    "pilula": { "normal": "pilula.png", "pressionado": "pilula_p.png" },
    "dpad":   { "normal": "dpad.png",   "pressionado": "dpad_p.png" }
  }
}
```

- `id`: minusculas, numeros e `_`, de 3 a 40 caracteres, igual ao nome do zip.
- `botao` (quadrado, botoes redondos), `pilula` (retangulo arredondado, Start/Select) e `dpad` (quadrado). Chave que faltar usa o desenho da skin Moderna.
- `pressionado` e opcional.

## Como contribuir / How to contribute

1. Faca um fork deste repositorio.
2. Coloque seu zip em `skins/<id>.zip`.
3. Adicione uma entrada em `index.json` (`id`, `nome`, `autor`, `versao`, `descricao`, `zip`).
4. Rode `python3 tools/validar.py` - tem que terminar com `TUDO OK`.
5. Abra um Pull Request. Para atualizar uma skin sua, aumente o numero de `versao`.

Envie apenas arte que voce criou ou tem permissao para compartilhar.
Do not submit artwork you do not own or have permission to share.
