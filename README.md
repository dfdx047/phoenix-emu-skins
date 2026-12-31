<h1 align="center">Phoenix Emu Skins</h1>

<p align="center">
  <b>Community controller skins for <a href="https://github.com/dfdx047/PhoenixEmu">Phoenix Emu</a>.</b>
</p>

<p align="center">
  English · <a href="README.pt-BR.md">Português (Brasil)</a>
</p>

In the app: **Controls > Download skins**.

## Format

A `.zip` (up to 6 MB, up to 16 files, no folders) containing:

- `skin.json`
- `.png` images with a transparent background (up to 1024 x 1024 px)

```json
{
  "id": "my_pack",
  "nome": "My Pack",
  "autor": "your_name",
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

- `id`: lowercase letters, numbers and `_`, 3 to 40 characters, same as the zip file name.
- `botao` (square image, round buttons), `pilula` (rounded rectangle, Start/Select) and `dpad` (square image). Any missing key falls back to the built-in Modern skin drawing.
- `pressionado` (pressed state) is optional.
- The JSON keys are in Portuguese on purpose, to match the app.

## How to contribute

1. Fork this repository.
2. Put your zip in `skins/<id>.zip`.
3. Add an entry to `index.json` (`id`, `nome`, `autor`, `versao`, `descricao`, `zip`).
4. Run `python3 tools/validar.py` - it must end with `TUDO OK`.
5. Open a Pull Request. To update one of your skins, increase its `versao`.

Only submit artwork you created or have permission to share.

## How to Credit & License

- Tooling in [`tools/`](tools/) is licensed under **MIT** ([`tools/LICENSE`](tools/LICENSE)).
- Skins created by **DFD (dfdx047)** (`nes_us.zip`, `snes_us.zip`, `teste_neon.zip`) are licensed under **CC-BY-4.0** ([`skins/LICENSE`](skins/LICENSE)).
- When reusing or adapting them, keep [NOTICE](NOTICE) and credit **DFD (dfdx047)** ([https://github.com/dfdx047/phoenix-emu-skins](https://github.com/dfdx047/phoenix-emu-skins)). Community-contributed skins remain credited to their respective authors.
