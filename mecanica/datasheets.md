# 15 - Datasheets Mecânicos (Ensaios V2 Igor3DP)

Tabela de dimensões reais das peças compradas, para modelar no Sculta. Só fatos com fonte.
**[V]** = lido em datasheet/desenho de fabricante ou catálogo (fonte ao lado). **[NV]** = não verificado em desenho oficial (vendedor genérico, inferência ou memória).
Data: 2026-12-17. Voltar: [[00 - MOC - Ensaios de Tração]] | Projeto: [[13 - Projeto Máquina Universal (Tração + Compressão)]] | Motores: [[14 - Motores e Drivers (Minebea 23KM-K144 + DM556)]]

> **Regra de modelagem:** onde há [NV], medir a peça real com paquímetro antes de cortar/furar. Onde há duas fontes que divergem, as duas estão listadas.

## Respostas rápidas
- **Furo central do 2020 = Ø4,2 mm (para rosca M5), NÃO 5,5 mm.** 5,5 mm é o furo de fixação dos BK12/BF12 e SK12 (provável confusão). Ver tabela 4.
- **Ponta fixa do SFU1605 p/ BK12 = rosca M12x1 (Ø12 mancal), não M10.** Ponta livre p/ BF12 = Ø10 com canal de anel Ø9,6. Duas fontes (TBI + Sorotec) concordam. Ver tabela 1b.
- **Existem duas castanhas "SFU1605" no mercado** (Ø48 flange/L50 vs Ø42 flange/L36). Confirmar com o vendedor antes de comprar.

## 1a. Fuso SFU1605 + castanha flangeada

| Dimensão | Valor (mm) | Status | Fonte |
|---|---|---|---|
| Ø fuso (d) | 16 | V | Anaheim L010974 |
| Passo (lead) | 5 | V | Anaheim L010974 |
| Ø esfera (Da) | 3,175 | V | Anaheim L010974 |
| Circuitos | 1x4 | V | Anaheim L010974 |
| Ø flange da castanha (A/DN1) | 48 | V | Anaheim; Sorotec |
| Espessura do flange (B/FN) | 10 | V | Anaheim; Sorotec |
| Círculo de furação (W/DN2) | 38 | V | Anaheim; Sorotec |
| Ø furo no flange (X/d1) | 5,5 | V | Anaheim (X); Sorotec (d1) |
| Quantidade de furos no flange | 4 | NV | CGTrader cita 4; padrão SFU. Ver variante abaixo |
| Ø corpo da castanha (D/DN3) | 28 | V | Anaheim; Sorotec |
| Comprimento total da castanha (L/LN) | 50 | V | Anaheim; Sorotec |
| Largura entre planos do flange (H/BN) | 40 | V | Anaheim; Sorotec |
| Furo de graxa (Q/TN) | M6 (graxeira 45° M6) | V | Anaheim; Sorotec |
| Capacidade dinâmica / estática | 1380 / 3052 kgf | V | Anaheim (Ca/Coa) |
| Variante curta (kit Handson) | flange Ø42, planos 34, corpo Ø22, L36, 6 furos M4 | V (do kit) | Handsontec "Ball Screw Kit 1605" (resumo de busca, PDF não lido por inteiro) |

Fontes: https://anaheimautomation.com/media/anaheim/literature/manuals/linearcomponents/L010974%20-%20SFU%20Ball%20Screw%20Spec%20Sheet.pdf ; https://www.upload.sorotec.de/doku/manuals/Datasheet_Ball_Spindles_en_Soro.pdf ; https://www.handsontec.com/dataspecs/linear%20motion/Ball%20Screw-Kit-1605.pdf

## 1b. Usinagem de ponta do fuso (padrão Sorotec, SFU1605 p/ BK12/BF12)

| Dimensão | Valor (mm) | Status | Fonte |
|---|---|---|---|
| Ponta FIXA: Ø assento do mancal (DK2) | 12 | V (ordem DK1/DK2 NV) | Sorotec; TBI A=12 |
| Ponta FIXA: Ø degrau (DK1) | 10 | V (função NV) | Sorotec; TBI B=10 |
| Ponta FIXA: rosca (DKT) | M12x1 | V | Sorotec; TBI BK12 |
| Ponta FIXA: comprimentos LK1 / LK2 / LKT | 15 / 39 / 15 | V | Sorotec |
| Ponta FIXA: comprimentos TBI (E / F) | 36 / 15 | V | TBI L011175 (difere de LK2=39: usar o do vendedor) |
| Ponta LIVRE: Ø mancal (DF1) | 10 | V | Sorotec; Anaheim BF12 d1=10 |
| Ponta LIVRE: Ø canal do anel (DF2) | 9,6 | V | Sorotec |
| Ponta LIVRE: comprimentos LF1 / LF2 | 11 / 8 | V | Sorotec |
| Premissa "M10" do Igor | não confirmada: BK12 = M12x1 | - | Sorotec + TBI |
| Tolerâncias | DK2 h6, DF1 g5 (típico) | NV | Sorotec |

Nota: o desenho exato (qual degrau tem a rosca) está só em imagem. Pedir o desenho de usinagem ao vendedor ou usar o STEP do BK12 da THK/Misumi. Fontes: Sorotec acima; https://anaheimautomation.com/media/anaheim/files/manuals/linearcomponents/L011175_-_TBI_Support_Unit_BK_Series.pdf

## 2. Mancais BK12 (fixo) e BF12 (livre)

| Dimensão | BK12 | BF12 | Status | Fonte |
|---|---|---|---|---|
| Ø furo/eixo do mancal (d1) | 12 | 10 | V | TBI/Anaheim; Sungil p.72 |
| L (espessura ao longo do eixo) | 25 | 20 | V | TBI; Anaheim BF12 |
| L1 / L2 / L3 | 5 / 29 / 5 | - | V | TBI; Sungil |
| B (largura) | 60 | 60 | V | TBI; Anaheim |
| H (altura total) | 43 | 43 | V | TBI; Anaheim |
| b (±0,02) | 30 | 30 | V | TBI; Anaheim |
| h (altura do centro do eixo, ±0,02) | 25 | 25 | V | TBI; Sungil |
| B1 | 34 | 34 | V | TBI; Anaheim |
| H1 | 32,5 (TBI) / 35 (Sungil) | 32,5 | V (divergem) | TBI; Sungil |
| E / P | 18 / 46 | 18 / 46 | V | TBI; Anaheim |
| C1 / C2 | 13 / 6 | - | V | Sungil |
| d2 | 5,5 | 5,5 | V | TBI; Sungil; Anaheim |
| X / Y / Z (furo / rebaixo / profundidade) | 6,6 / 10,8 / 6 (Sungil; TBI lista 1,5) | 6,6 / 10,8 / 1,5 | V valores, NV significado | Sungil p.72; TBI |
| Mapa exato dos 4 furos de fixação | P=46 na largura; E=18 | idem | NV | pegar STEP no fabricante |
| Rolamento | contato angular, par pré-carregado | esfera de sulco profundo 1 fileira | V | Acorn; Anaheim |
| Massa | 390 g | - | V | Sungil |

Fontes: https://anaheimautomation.com/media/anaheim/files/manuals/linearcomponents/L011175_-_TBI_Support_Unit_BK_Series.pdf ; https://anaheimautomation.com/tbi-bsc-su-bf12.html ; https://in.c.misumi-ec.com/book/VONA1_SGL_V/pdf/0072.pdf (Sungil, p.72) ; https://acorn-ind.co.uk/p/bf12-thk

## 3. LM12UU + suporte SK12 + eixo Ø12

| Peça / Dimensão | Valor (mm) | Status | Fonte |
|---|---|---|---|
| LM12UU: Ø interno / Ø externo / comprimento | 12 / 21 / 30 | V | https://simplybearings.co.uk/shop/p690005/LM12UU-Closed-Linear-Ball-Bushing-with-Rubber-Seals-12x21x30mm/product_info.html ; RS 0576524 |
| LM12UU: distância dos anéis (L1) / largura do canal (L2) | 23 / 1,3 | NV | listagem Samick (albeco.com.pl) |
| LM12UU: carga dinâmica | ~410 N | NV | listagens varejo |
| SK12: Ø eixo (D) | 12 | V | SK steel shaft supports spec (Motion-and-Drives) |
| SK12: h (centro do eixo) | 23 | V | idem |
| SK12: E / W / L | 21 / 42 / 14 | V | idem |
| SK12: F / G / P | 37,5 / 6 / 20 | V valores, NV significado (F ≈ altura total, G ≈ espessura da base) | idem |
| SK12: B (espaço entre furos) | 32 | V | idem |
| SK12: furo de fixação S | Ø5,5 (M5) | V | idem |
| SK12: parafuso de aperto do eixo | M4 | V | idem |
| Eixo retificado Ø12 (tolerância) | h6 (típico) | NV | genérico |

Fonte SK12: https://cdn.shopify.com/s/files/1/0509/9690/4105/files/SK_supports_technical_specification.pdf (rev. 12.03.2021). Vendedor mostra 14 x 42 x 38 (LxWxH): https://www.manomano.co.uk/p/pack-sk12-linear-shaft-support-12mm-cnc-linear-motion-ball-slide-units-rail-support-shaft-guide-for-3d-printer-multi-axis-machine-mumu-88457722 (NV).
SHF12 (alternativa de ponta de eixo mais rígida): não pesquisado [NV].

## 4. Perfil de alumínio 2020 (tipo B e V-slot)

| Dimensão | Valor (mm) | Status | Fonte |
|---|---|---|---|
| Seção | 20 x 20 | V | Misumi/Zoro (listagens) |
| **Furo central** | **Ø4,2 (4,19 medido em listagem Zoro)**, para rosca M5x0,8 | V (broca M5 = 4,2) / NV (desenho OpenBuilds não lido) | Zoro listing "Bore Dia. 4.19 mm"; McMaster 8305A16 e Würth: M5 -> broca 4,2 |
| Abertura do rasgo | 6 (Misumi, tipo B); algumas marcas 5,26 | V / NV (varia por marca) | Misumi uk.misumi-ec.com/vona2/detail/110302684010 (listagem, não carregou); Zoro G7578663 |
| Parafuso do rasgo | M5 (porca T M5) | V | Misumi |
| V-slot OpenBuilds: furo central / abertura | 4,2 / ~6,2 | NV | memória do catálogo OpenBuilds (site não acessível) |
| Cantoneira padrão 2020 | 20x20, parafuso M5, furo Ø5,5 | NV | genérico |

Fontes: https://zoro.com/8020-extrusion-t-slot-20s-4m-l-20-mm-w-20-2020-4m/i/G7578663 ; https://www.mcmaster.com/product/8305A16/

## 5. Motor NEMA23 Minebea 23KM-K144 (NMB)

Fonte única: https://nmbtc.com/wp-content/uploads/parts/documents/23KM-K%20data%20sheet.pdf (lida em PDF)

| Dimensão | Valor | Status |
|---|---|---|
| Flange (quadrado) | 56,4 mm (2,22") | V |
| Comprimento do corpo (K1xx, L máx) | 66 mm (2,60") | V |
| Quadrado de furação | 47,14 ±0,2 mm (1,86") | V |
| Furos | 4 x Ø5,08 passantes (0,20") | V |
| Piloto (pescoço) | Ø38,1 -0,05 mm | V |
| Altura do piloto | 1,59 mm (0,06") | V (lido do desenho; confirmar) |
| Eixo | Ø6,35 -0,013 (Ø8 opcional) | V |
| Comprimento útil do eixo | 20,64 ±0,5 mm (0,81") | V |
| Chato / rebaixo do eixo (4,76 e 11,5/5,0 no desenho) | não atribuído | NV |
| Saída de cabo | conector JST XHP-6, 6 pinos | V |
| Corrente / torque (K144U / K144B) | 3,0 A, 1,05 N·m / 2,1 A, 1,25 N·m | V |
| Massa | 680 g | V |

## 6. Polias GT2 e correia

| Item | Valor | Status | Fonte |
|---|---|---|---|
| Passo | 2 mm | V | norma GT2 |
| Ø primitivo 20T | 12,73 (=20x2/pi) | V (cálculo) | - |
| Ø primitivo 40T | 25,46 | V (cálculo) | - |
| Ø externo 20T | 12,2 | V | Adafruit 1251 (dentado) |
| Ø externo 40T | ~24,9 (primitivo -0,5) | NV | extrapolação |
| Flange 20T / comprimento total 20T (6 mm) | Ø16 / 16 | V | https://www.adafruit.com/product/1251 |
| Furos disponíveis 40T | 5, 6, 6,35, 8, 10, 12 mm | NV (listagem eBay) | ebay 404982007147 |
| Largura de correia | 6 e 9 mm | NV (comum; 6 e 10 mais usuais) | varejo |
| Cubo (Ø e comprimento) e parafuso de fixação | tipicamente M3 x2 | NV | variam por marca; medir a peça |
| Furo 6,35 selecionável em Misumi (formas H, P, V, F) | sim | V | https://my.misumi-ec.com/pdf/fa/2015/p1_1415_002.pdf |

**Comprimento de correia fechada** (C = distância entre centros, d1/d2 = Ø primitivos, z = dentes):
`L = 2C + pi(d1+d2)/2 + (d2-d1)^2 / (4C)` (aprox.), com `L = 2 mm x nº dentes`. Inverso: `C = (b + sqrt(b^2 - 8(d2-d1)^2)) / 8`, `b = 2L - pi(d1+d2)`.
Para os 2 fusos com polias iguais: `L = 2C + pi*d` (d=12,73 p/ 20T). Correias fechadas GT2 6 mm comuns: tamanhos em passos de 2 mm (ex.: 200, 280, 300, 400, 500, 600 mm), lista exata NV.

## 7. Célula de carga tipo S 200 kg

| Item | Valor | Status | Fonte |
|---|---|---|---|
| Sparkfun TAS501 200 kg (genérica) | 51 x 19 x 76 mm; 2 furos M4 + 2 furos M5 passantes | V (sem eixos rotulados) | https://www.sparkfun.com/load-cell-200kg-s-type-tas501.html |
| Zemic H3G 250-500 kg (proxy de forma) | L 50,8; H 63,5; H1 10,16; W1 19,05; W 22,8; rosca M12x1,75 | V (para 250 kg, não 200) | https://cdn.shopify.com/s/files/1/0489/6990/8374/files/H3G_Spec_sheet.pdf |
| DYLY-102 200 kg: dimensões e rosca | não publicadas (só 1 t: 70x64x25, M16x2; 2-7 t: M20x2,5) | NV | https://ksensors.co.kr/?p=284396 |
| "M12" do pedido | só confirmado na H3G 250-1000 kg; o 200 kg genérico pode ser M8/M10/M12 | NV | medir ou pedir desenho ao vendedor |

## 8. Acoplamento flexível (opções diretas 6,35-10 mm)

| Item | Valor | Status |
|---|---|---|
| Acoplamento flexível 6,35 -> 10 mm, típico D25 x L30 | sem datasheet verificado | NV |
| Kit SFU1605 com BK12/BF12 já inclui 1 acoplamento | sim (listagens eBay/VXB) | NV (dimensões não listadas) |
Medir a peça real. A rota principal usa correia GT2 (sem acoplamento).

## 9. Drivers, fonte e redutor (para empacotar na base)

| Peça | Dimensão (mm) | Status | Fonte |
|---|---|---|---|
| DM556 (Leadshine, clone DM556S/T) | 118 x 75,5 x 34 | V (listagem DM556S) | manual DM556S via OMC; Sorotec DM556EU p.1/2 |
| DM556: furos de fixação (espaçamento 112) | não confirmado | NV | desenho está em imagem no manual |
| DM556: montar na vertical (dissipação) | sim | V | manual Leadshine DM556 |
| Fonte Mean Well S-240-24 | 190 x 93 x 65 (C x L x A) | V | https://www.meanwell.com/Upload/PDF/S-240/S-240-SPEC.PDF |
| S-240-24: furos | base 3x M4 prof. 6; lateral 4x M3 prof. 6 | V (cotas: 190, 171,25, 159,5, 139,5, 133, 93, 84,5, 62,5, 49,5, 44 no desenho; atribuição NV) | idem, caso 911 |
| Módulo LM2596 | ~43 x 21 x 13/14 (ou 45 x 20 x 14) | V (varejo) / NV (variação por vendedor) | protosupplies.com/?p=7588 ; cirkitdesigner |
| LM2596: furos | espaçamento não confirmado | NV | medir |

## 10. Placa de controle ESP32 (PCB do projeto)

| Item | Valor | Status |
|---|---|---|
| Placa ESP32 v3.1 dupla face | 82 x 62 mm (CONCEPCAO.md diz 81 x 62) | V (projeto, divergência de 1 mm; confirmar no .kicad_pcb) |
Pasta: `Desktop\Placa ESP32 Tracao`; nota: [[14 - Placa de Controle ESP32 (PCB caseira)]].

## Riscos
1. Castanha SFU1605: duas variantes (Ø48 L50 4 furos vs Ø42 L36 6xM4). Comprar com o desenho do vendedor.
2. Ponta do fuso: rosca é M12x1 no BK12 (não M10) e o comprimento diverge entre TBI (36) e Sorotec (39). Fixar com o vendedor.
3. BK12/BF12: mapa exato dos 4 furos e H1 (32,5 vs 35) não fechados; baixar STEP.
4. Célula S 200 kg: dimensões e rosca não verificadas; projetar a travessa com adaptador/furo ajustável.
5. DM556 e LM2596: furos de fixação não confirmados; projetar fixação com folga e medir.
6. Furo 2020 = 4,2 mm: se a macheação M5 for feita em Ø5,5 a rosca falha.
