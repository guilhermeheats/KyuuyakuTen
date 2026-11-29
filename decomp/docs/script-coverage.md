# Cobertura do script — MT1

Este documento regista, de forma reproduzível, quanto texto do script
ainda está em japonês no build final. É a fonte para as próximas
passagens de tradução.

## Método

`decomp/build/text/script_jp.json` é produzido por
`tools/extract_text.py` a partir da ROM japonesa e contém **1470 runs**
(blocos de texto com ponteiro próprio) nos bancos `$10` e `$11`.

O conjunto de offsets já traduzidos é a união de todos os
`decomp/translations/*.json` (UI, script, batalha, descrições, raças,
nomes, etc.). Um run conta como traduzido quando o seu *file offset*
está nessa união.

## Estado atual

- runs extraídos: **1470**
- offsets traduzidos (união de todos os ficheiros): **785**
- runs ainda com japonês no ROM final: **339** (≈ 3 mil caracteres)
- desses, **131** são o pool de batalha substituído (banco `$29`);
  o script **vivo** pendente é **208 runs / ≈1.914 caracteres**

Distribuição por banco:

| Banco | Runs | Caracteres |
|---|---:|---:|
| `$10` | 196 | 1.845 |
| `$11` | 12 | 69 |

## Clusters pendentes

| Cluster | Runs | Chars | Primeiro texto |
|---|---:|---:|---|
| `$10:D121-E671` | 194 | 1840 | `然、モーラが海へ沈み` |
| `$10:98DB-98DB` | 1 | 3 | `後ろで` |
| `$10:E926-E926` | 1 | 2 | `ダ悲` |
| `$11:8B70-8D6F` | 9 | 53 | `＄５００と「宝玉」を` |
| `$11:A435-A55A` | 3 | 16 | `を唱えた` (provável resíduo de batalha) |

Notas:

- O restaurante, o velho crítico (`$10:8465-8B87`), o bloco de
  NPCs/portas/estátua/quatro crianças/aliada/fusão/enigmas/minotauro
  (`$10:8BB2-9C5F`) e os três primeiros arcos da história
  (`$10:A221-D111`) já foram traduzidos.
- `$10:98DB` é o fragmento `後ろで` ("behind"), parte de uma composição;
  fica para a revisão dos fragmentos.
- O cluster `$10:A221-E671` é a história principal (quatro crianças,
  irmãos Dares/In/Ref/Mel, estátua, minotauro, etc.).
- `$11:8FED-8FED` é uma cópia de 2 caracteres de `買う` (a versão
  usada, com espaço, já está traduzida em `menu_pt.json`).
- `$11:A435-B12B` contém a tabela/pool **original** de batalha
  (`$11:A5A4` tabela, `$11:A6C6-B13D` pool). O `patch_battle.py` repacka
  essas mensagens traduzidas para o banco `$29` e redireciona o setup;
  o ROM final mostra `APARECEU!`/`COMANDO?` do banco `$29`. Este cluster
  é, portanto, **dados mortos** no ROM final e não precisa de tradução.
  Restam apenas 3 fragmentos antes da tabela (`を唱えた`,
  `の必要はない` ×2), também substituídos pelo caminho de batalha.
- Os 9 runs de `$11:8B70-8D6F` são **fragmentos dinâmicos** de loot
  (`」を`, `手に入れた`, `＄５００と「宝玉」を`). A tradução tem de
  respeitar a ordem dos fragmentos e o placeholder `<01 05>` do nome do
  item; ficam para uma passagem dedicada.

## Concluído nesta passagem

- Elevador/instalações, baús e diálogo do Jack Frost
  (`$11:8038-8D96`, subconjunto autocontido): 103 entradas.
- Descrições de itens especiais (`$11:C6EB-C9F3`): 23 entradas.
- Menus/compras, personagens de bar, equipamentos e diálogos de fusão
  (`$11:8FED-A001`): 188 entradas.
- Restaurante e velho crítico (`$10:8465-8B87`): 64 entradas
  (`FOIE GRAS`, `EELBOWL`, `WITH TAX: $2060`, `SO TASTY!`, ...).
- NPCs/portas/estátua/quatro crianças/aliada/host/fusão/enigmas/
  minotauro (`$10:8BB2-9C5F`): 147 entradas.
- Primeiro arco da história (`$10:A221-B45F`): 132 entradas — abertura,
  loja, oficina, templo de Moloch, bar e créditos.
- Segundo arco da história (`$10:AE1A-C0E9`): 142 entradas — crítico
  gastronômico, Mesias/Diva, sabat de Leonardo, Ginza e ilha Zaratan.
- Terceiro arco da história (`$10:C14D-D111`): 149 entradas — Shinjuku,
  loja de drogas da Mayumi, Torre de Tóquio, fronteira de Zaratan.

`script_pt.json` e `script_en.json` passaram de 90 para **1038
entradas**.

## Como continuar

1. Escolher um cluster (recomendado: `$11:8FED-A001`, menus/compras,
   por ser compacto).
2. Extrair os runs com `tools/extract_text.py` e traduzir mantendo
   `length`/2 caracteres full-width por run.
3. Aplicar `make full-pt`/`full-names`, conferir o BPS contra a ROM
   japonesa e validar a cena no recomp.
4. Repetir para os restantes clusters; o restaurante e a história
   principal exigem contexto de cena e revisão de terminologia.
