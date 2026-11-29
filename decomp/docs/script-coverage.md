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
- runs com japonês no ROM final: **146**
- desses, **131** são o pool de batalha substituído (banco `$29`)
- **script vivo pendente: 15 runs / 81 caracteres**

A **história principal está traduzida**. Os 15 runs restantes são apenas
fragmentos conectores de loot e resíduo de batalha:

| Endereço | Texto | Nota |
|---|---|---|
| `$10:98DB` | `後ろで` | fragmento de composição |
| `$10:D42E` | `」を手に入れた` | conector de loot (duplicado) |
| `$10:E926` | `ダ悲` | resíduo de 2 caracteres |
| `$11:8B70-8D6F` | `＄５００と「宝玉」を`, `」を`, `手に入れた`, `ＭＡＧを` | loot dinâmico |
| `$11:A435-A55A` | `を唱えた`, `の必要はない` | resíduo de batalha (banco `$29`) |

### Loot dinâmico

Os fragmentos de `$11:8B70-8D6F` intercalam com o placeholder `<01 05>`
do nome do item e com `<01 02>/<01 03>` de início/fim. A tradução tem de
respeitar a ordem fixa do motor (nome do item + sufixo), por isso ficam
para uma passagem dedicada; o texto visível dos baús usa também as
mensagens estáticas já traduzidas (`BAU!`, `ABRIR?`, `VAZIO`...).

### Concluído ao longo das passagens

- Elevador/instalações, baús e Jack Frost (`$11:8038-8D96`).
- Descrições de itens especiais (`$11:C6EB-C9F3`).
- Menus/compras, bar, equipamentos e fusão (`$11:8FED-A001`).
- Restaurante e velho crítico (`$10:8465-8B87`).
- NPCs/portas/estátua/quatro crianças/aliada/fusão/enigmas/minotauro
  (`$10:8BB2-9C5F`).
- História principal em quatro arcos (`$10:A221-E671`).

`script_pt.json` e `script_en.json` passaram de 90 para **1231
entradas**.

## Como continuar

1. Fragments de loot (`$11:8B70-8D6F`): traduzir respeitando a ordem
   fixa do motor (`<01 05>` = nome do item, `<01 02>/<01 03>` =
   início/fim). Testar visualmente num baú.
2. Resíduo de batalha (`$11:A435-A55A`): confirmar que o banco `$29`
   o substitui e remover da lista se for dados mortos.
3. Regenerar o recomp a partir de `full_pt.sfc` para validar batalha e
   nomes AOT no oráculo.
4. Página 8x8 com acentos para PT-BR completo.
5. MT2.
