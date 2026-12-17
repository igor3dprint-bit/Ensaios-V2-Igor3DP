# 14 - Motores e Drivers (Minebea 23KM-K144 + DM556)

Máquina v2: 2x Minebea NEMA23 23KM-K144 + 2x Leadshine DM556, fonte 24 V 10 A, 2x SFU1605 (passo 5 mm), sincronismo por correia. Carga máx. 1,8 kN, velocidade ~1,5 mm/s.
Ver [[13 - Projeto Máquina Universal (Tração + Compressão)]] e [[14 - Placa de Controle ESP32 (PCB caseira)]].

## Fontes
- [M] Minebea/NMB 23KM-K data sheet: https://nmbtc.com/wp-content/uploads/parts/documents/23KM-K%20data%20sheet.pdf
- [D] Leadshine DM556 User's Manual V1.0: https://cdn.shopify.com/s/files/1/0250/8347/8109/files/DM556.pdf
- [NV] = não verificado em datasheet.

## Motor 23KM-K144 (datasheet [M])
Variante pelo sufixo da etiqueta: **U** = unipolar (6 fios), **B** = bipolar (4 fios). Conferir na etiqueta do motor.

| Item | 23KM-K144U | 23KM-K144B | Fonte |
|---|---|---|---|
| Ângulo de passo | 1,8° | 1,8° | [M] |
| Ligação | Unipolar, 6 fios | Bipolar, 4 fios | [M] |
| Corrente nominal/fase | 3,0 A | 2,1 A | [M] |
| Resistência/fase | 1,0 Ω | 2,0 Ω | [M] |
| Indutância/fase | 2,2 mH | 8,7 mH | [M] |
| Torque de retenção | 1050 mN·m | 1250 mN·m | [M] |
| Inércia do rotor | 290 g·cm² | 290 g·cm² | [M] |
| Torque de detenção | 49 mN·m | 49 mN·m | [M] |
| Massa | 900 g | 900 g | [M] |
| Comprimento L (K1**) | 66 mm | 66 mm | [M] |
| Flange / furação | 56,4 mm / 4x Ø5,08 em 47,14 mm | igual | [M] |
| Eixo | **Ø6,35 mm (padrão)**; Ø8 mm é opção | igual | [M] |
| Conector | JST XH 6 vias (S6B-XH-A-1 / XHP-6) | [NV] | [M] |
| Pinagem | 1..6 = A, A COM, Ā, B, B COM, B̄ (ordem lida no PDF) | — | [M] |
| Cores dos fios | [NV] | [NV] | — |
| Curva torque × velocidade | 24 V, chopper; K144U 3,0 A / K144B 2,1 A; valores [NV] (só gráfico) | | [M] |

Eixo: o padrão é 6,35 mm. Medir com paquímetro antes de comprar o acoplador/polia (a opção 8 mm existe).

## Driver DM556 (manual [D])
| Item | Valor | Fonte |
|---|---|---|
| Alimentação | +20 a +45 VDC (típ. 36 V) | [D] |
| Corrente de saída | 0,5 a 5,6 A pico (4,0 A RMS) | [D] |
| Corrente de sinal lógico | 7 / 10 / 16 mA (mín/típ/máx) | [D] |
| Nível do sinal PUL/DIR/ENA | 4-5 V = alto; 0-0,5 V = baixo; resistor em série p/ 12 V/24 V | [D] |
| Largura mínima de pulso | 2,5 µs; DIR 5 µs antes do PUL | [D] |
| Frequência máx. de pulso | 200 kHz | [D] |
| Regra 6 fios meia bobina / 4 fios | pico = I_fase × 1,4 | [D] |
| SW4 | OFF = corrente parada 50%; ON = 100% | [D] |

### Corrente (SW1-SW3)
| Pico | RMS | SW1 | SW2 | SW3 |
|---|---|---|---|---|
| Padrão/software | — | OFF | OFF | OFF |
| 2,1 A | 1,5 A | ON | OFF | OFF |
| 2,7 A | 1,9 A | OFF | ON | OFF |
| 3,2 A | 2,3 A | ON | ON | OFF |
| 3,8 A | 2,7 A | OFF | OFF | ON |
| 4,3 A | 3,1 A | ON | OFF | ON |
| 4,9 A | 3,5 A | OFF | ON | ON |
| 5,6 A | 4,0 A | ON | ON | ON |

### Micropasso (SW5-SW8), parcial
| Passos/volta | SW5 | SW6 | SW7 | SW8 |
|---|---|---|---|---|
| 400 | OFF | ON | ON | ON |
| 800 | ON | OFF | ON | ON |
| 1600 | OFF | OFF | ON | ON |
| 3200 | ON | ON | OFF | ON |

### ESP32 3,3 V
- O manual pede 4-5 V em nível alto. 3,3 V direto **não é garantido**.
- Solução: ligar em anodo comum. PUL+/DIR+/ENA+ no 5 V. PUL-/DIR-/ENA- no coletor de um NPN (ou 74HCT245 a 5 V) acionado pelo ESP32.
- Com isso a lógica fica invertida. Ajustar o firmware (pulso ativo em nível baixo).

## Ajuste recomendado do DM556
| Motor | Ligação | Corrente-alvo | DIP SW1-3 | Observação |
|---|---|---|---|---|
| Motor do Igor (4 fios, etiqueta 3 A, 2026-12-17) | bipolar | ~90% de 3 A RMS | **OFF OFF ON** (3,8 pk / 2,7 RMS) | etiqueta vence datasheet (que diz 2,1 A p/ K144B). Testar temperatura ≤ 80 °C na carcaça |
| K144U (6 fios) | bobina inteira (série, sem COM) | 3,0 / 1,4 = 2,14 A RMS | **OFF ON OFF** (2,7 pk / 1,9 RMS) | melhor torque em baixa rotação |
| K144U (6 fios) | meia bobina (A + COM) | 3,0 × 1,4 = 4,2 A pico | ON OFF ON (4,3 pk / 3,1 RMS) | não precisa: velocidade é baixa |

- SW4 = **ON** (corrente total parado). Motivo: o fuso de esferas é reversível sob carga.
- Micropasso: 1600 passos/volta (OFF OFF ON ON). Resolução 5 mm / 1600 = 3,1 µm por passo (sem redução).

## Cálculos
Torque no fuso: T = F × p / (2π × η) = 1800 × 0,005 / (2π × 0,9) = **1,59 N·m total**.

| Caso | Torque por motor | Rotação do motor a 1,5 mm/s | Freq. de passo cheio |
|---|---|---|---|
| Direto (1:1) | 0,80 N·m | 18 rpm | 60 Hz |
| Redução 1:2 (η correia 0,95) | 0,42 N·m | 36 rpm | 120 Hz |

Torque disponível (estimativa conservadora):
- K144B a 1,9 A: 1,25 × 1,9/2,1 = 1,13 N·m de retenção.
- Torque útil em movimento ≈ 70% da retenção = **0,79 N·m** [estimativa; a curva de [M] começa em 100 Hz, valor exato NV].

| Caso | Disponível | Necessário | Margem |
|---|---|---|---|
| Direto 1:1 | 0,79 N·m | 0,80 N·m | **~1,0x (sem margem)** |
| Redução 1:2 | 0,79 N·m | 0,42 N·m | **~1,9x** |

Conclusão: **usar redução 1:2**. Direto não tem margem para 1,8 kN.

Torque de retorno (fuso reversível, η_rev ≈ 0,8 [estimativa]): 1800 × 0,005 × 0,8 / (2π) = 1,15 N·m total = 0,57 N·m/motor direto, 0,29 N·m/motor com 1:2. Com SW4 OFF (50%), retenção cai a ~0,56 N·m. Por isso SW4 ON.

### Fonte
- Cobre por motor (K144B, 2 fases, 1,9 A, 2,0 Ω): 2 × 1,9² × 2,0 = 14,4 W.
- Potência mecânica por motor (1:2): 0,42 × 36 × 2π/60 = 1,6 W.
- Perdas do driver ≈ 4 W/driver [estimativa].
- Total: 2 × 20 W + 2 W (ESP32, HX711, LCD) ≈ **42 W ≈ 1,8 A a 24 V**.
- Fonte 24 V 10 A (240 W): margem **~5,7x**. Suficiente.
- 24 V está 4 V acima do mínimo do DM556 (20 V). OK para baixa velocidade.

## Modos de falha e mitigação
| Falha | Mitigação |
|---|---|
| ESP32 3,3 V não aciona o optoacoplador | Anodo comum no 5 V + NPN/74HCT245 |
| Perda de passo direto 1:1 a 1,8 kN | Redução 1:2 |
| Fuso retorna sob carga com motor parado | SW4 ON (corrente total) |
| Variante errada (U vs B) → corrente errada | Ler sufixo da etiqueta antes de ligar |
| Ligar 6 fios com COM no driver | Isolar os fios COM (pino 2 e 5) |
| Acoplador errado (6,35 vs 8) | Medir o eixo com paquímetro |
| Dois motores fora de sincronismo | Correia fechada nos 2 fusos; mesmo DIP nos 2 drivers |
| Queda da fonte abaixo de 20 V | Fonte 24 V regulada; cabo curto e grosso (≥ 1 mm²) |
| Driver superaquece | Montar na vertical, ventilação; corrente 1,9 A RMS |
