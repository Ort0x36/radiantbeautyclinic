# Site: Radiant Beauty Clinic (prévia)

- **Gerar:** dentro de `site/`, `python3 assets-src/build.py` (gera `index.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`).
- **Logo:** `python3 assets-src/logo.py` gera `assets-src/marca.svg.txt`, `assets-src/favicon.svg.txt` e `logo.svg` (curvas a partir de Cormorant Upright SemiBold e Onest 600, em `assets-src/fontes-logo/`).
- **Imagem do link:** `python3 assets-src/make_og.py` (1200x630, abaixo de 300 KB).
- **WhatsApp:** `WHATSAPP_NUMBER` no script do `assets-src/index.src.html`. Vazio na prévia (abre uma janela com o texto e "copiar"). Quando liberar: `"353838517983"`.
- **Black Friday:** `BF_FIM` no script (o bloco e o preço de corpo inteiro somem a partir dessa data). Testes: `?bf=1`, `?bf=0`, `?hoje=AAAA-MM-DD`.
- **Horário ao vivo:** `HORAS` no script (Europe/Dublin). Teste com `?t=HH:MM&d=N` (0 = domingo). Idioma: `?lang=pt`.
- **Preços:** tabela `SERV` (laser) e `OBJ` (objetivos), copiadas do Fresha em 30/11/2026.
- **Fotos (`img/`):** galeria da clínica no Fresha (Regiane de uniforme e a sala) e quadros dos reels do Instagram @radiantbeauty.clinic, recortados sem legenda. Nenhuma criança.
