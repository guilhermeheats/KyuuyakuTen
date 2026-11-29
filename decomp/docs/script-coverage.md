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
- runs ainda com japonês: **971** (≈ **9.177 caracteres**)

Distribuição por banco:

| Banco | Runs | Caracteres |
|---|---:|---:|
| `$10` | 827 | 8.078 |
| `$11` | 144 | 1.099 |

## Clusters pendentes

| Cluster | Runs | Chars | Primeiro texto |
|---|---:|---:|---|
| `$10:8465-9C5F` | 212 | 2081 | `メニューが気にいらないようですね` |
| `$10:A221-E671` | 614 | 5995 | `今のは何だったのだろう？` |
| `$10:E926-E926` | 1 | 2 | `ダ悲` |
| `$11:8B70-8D6F` | 9 | 53 | `＄５００と「宝玉」を` |
| `$11:8FED-8FED` | 1 | 2 | `買う` |
| `$11:A435-B12B` | 134 | 1044 | `を唱えた` |

Notas:

- O cluster `$10:8465-9C5F` inclui o restaurante (menus, preços,
  atendimento) e diálogos de NPCs.
- O cluster `$10:A221-E671` é a história principal (quatro crianças,
  irmãos Dares/In/Ref/Mel, estátua, minotauro, etc.).
- `$11:8FED-8FED` é uma cópia de 2 caracteres de `買う` (a versão
  usada, com espaço, já está traduzida em `menu_pt.json`).
- `$11:A435-B12B` são mensagens de batalha/magias e nomes.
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

`script_pt.json` e `script_en.json` passaram de 90 para **404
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
