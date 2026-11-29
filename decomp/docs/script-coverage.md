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
- runs com japonês no ROM final: **131**
- **script vivo pendente: 0 runs**

Os 131 runs restantes são exclusivamente o **pool de batalha original**
`$11:A5A4-B13D`, que o `patch_battle.py` substitui por `battle_pt.json`
no banco `$29`. Não são texto visível no ROM final.

A **tradução do texto visível está completa**: história, menus, lojas,
itens, descrições, batalha, status, criação, lenda, NPCs e fragmentos de
loot foram traduzidos em EN e PT-BR.

### Fragmentos de loot (resolvidos)

Os conectores de loot em `$11:8B70-8D6F` foram traduzidos respeitando a
ordem fixa do motor:

- `＄５００と「宝玉」を` / `手に入れた` → `$500+JOIA` / `PEGOU`;
- `」を` → `」` (mantém as aspas japonesas em torno do nome dinâmico
  `<01 05>`);
- `ＭＡＧを` / `手に入れた` → `MAG` / `PEGOU`;
- `」を手に入れた` → `」 PEGOU`;
- `後ろで` / `ダ悲` → `BY ` / `..` (fragmentos residuais).

### Concluído ao longo das passagens

- Elevador/instalações, baús e Jack Frost (`$11:8038-8D96`).
- Descrições de itens especiais (`$11:C6EB-C9F3`).
- Menus/compras, bar, equipamentos e fusão (`$11:8FED-A001`).
- Restaurante e velho crítico (`$10:8465-8B87`).
- NPCs/portas/estátua/quatro crianças/aliada/fusão/enigmas/minotauro
  (`$10:8BB2-9C5F`).
- História principal em quatro arcos (`$10:A221-E671`).

`script_pt.json` e `script_en.json` passaram de 90 para **1246
entradas**.

## Como continuar

1. Regenerar o recomp a partir de `full_pt.sfc` para validar batalha e
   nomes AOT no oráculo (o código AOT atual vem da ROM japonesa).
2. Página 8x8 com acentos para PT-BR completo.
3. Revisão de terminologia e validação cena a cena no recomp.
4. MT2.
