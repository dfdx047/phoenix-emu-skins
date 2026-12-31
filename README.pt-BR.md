<h1 align="center">Phoenix Emu Skins</h1>

<p align="center">
  <b>Skins de controles da comunidade para o <a href="https://github.com/dfdx047/PhoenixEmu">Phoenix Emu</a>.</b>
</p>

<p align="center">
  <a href="README.md">English</a> · Português (Brasil)
</p>

No app: **Controles > Baixar skins**.

## Formato

Um `.zip` (até 6 MB, até 16 arquivos, sem pastas) com:

- `skin.json`
- imagens `.png` com fundo transparente (até 1024 x 1024 px)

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

- `id`: letras minúsculas, números e `_`, de 3 a 40 caracteres, igual ao nome do zip.
- `botao` (imagem quadrada, botões redondos), `pilula` (retângulo arredondado, Start/Select) e `dpad` (imagem quadrada). Chave que faltar usa o desenho da skin Moderna.
- `pressionado` (estado apertado) é opcional.
- As chaves do JSON estão em português de propósito, para casar com o app.

## Como contribuir

1. Faça um fork deste repositório.
2. Coloque seu zip em `skins/<id>.zip`.
3. Adicione uma entrada em `index.json` (`id`, `nome`, `autor`, `versao`, `descricao`, `zip`).
4. Rode `python3 tools/validar.py` - tem que terminar com `TUDO OK`.
5. Abra um Pull Request. Para atualizar uma skin sua, aumente o número de `versao`.

Envie apenas arte que você criou ou tem permissão para compartilhar.

## Como dar crédito e Licença

- Os scripts em [`tools/`](tools/) são licenciados sob **MIT** ([`tools/LICENSE`](tools/LICENSE)).
- As skins criadas por **DFD (dfdx047)** (`nes_us.zip`, `snes_us.zip`, `teste_neon.zip`) são licenciadas sob **CC-BY-4.0** ([`skins/LICENSE`](skins/LICENSE)).
- Ao reutilizar ou adaptar, mantenha o [NOTICE](NOTICE) e dê crédito a **DFD (dfdx047)** ([https://github.com/dfdx047/phoenix-emu-skins](https://github.com/dfdx047/phoenix-emu-skins)). Skins enviadas por terceiros mantêm os créditos e direitos de seus respectivos autores.
