---
tags: [tracao, projeto, design, fuso-esferas, compressao]
criado: 2026-11-27
tipo: nota-de-projeto
---

# Máquina Universal Tração + Compressão (2x SFU1605) — nota de design

Conceito, sem código. Volta ao [[00 - MOC - Ensaios de Tração]]. Relacionada: [[01 - Máquina e Hardware]], [[03 - Calibração e Constantes]], [[08 - Como Reproduzir a Máquina]].

## Fatos (loja Oceantech)
- Fuso: SFU1605 laminado C7, passo 5 mm, Ø16, folga axial castanha 0,025 mm, comprimentos 250-1500 mm. Variantes sem usinagem das pontas existem em outros itens da loja; a página do SFU1605 não detalha usinagem nem flange — **confirmar no pedido**.
- Acoplamento: flexível Ø30x40 com chaveta/parafuso, furos 10x6,35 / 10x8 / 12x8 etc. Escolher o furo pelo eixo do motor (6,35 ou 8) x ponta do fuso (usinada, tipicamente 12 mm → 8x12).
- Motor NEMA23 sem spec: assumido 1,2-1,9 Nm de retenção, eixo 6,35 ou 8 mm. Célula 200 kg: assumida tipo S (tração+compressão); não confirmada.

## Decisão: layout 2 zonas (travessa entre cabeçote superior e inferior)
Célula fixa num cabeçote; travessa móvel. Subir = tração (zona superior), descer = compressão (zona inferior), sem re-rigging. Reverter a mesma garra exige trocar garra e acoplar o carregamento no mesmo ponto (folga ao inverter), por isso foi descartado.

## Força
F = 2π·η·T/passo. η=0,9, passo 5 mm: 1 N·m => ~1130 N por fuso.
- 2 fusos a 1,0 N·m úteis: ~2,3 kN; a 1,5 N·m: ~3,4 kN (teórico, sem derate).
- Gargalo real: corrente do TB6600 e queda de torque com a velocidade, não o motor.
- Célula: 200 kgf = 1960 N (sobrecarga segura ~150%).
- **Projetar a estrutura p/ 3 kN; limitar por software em 1,8 kN (~184 kgf).**
- Fuso de esferas NÃO é autotravante: sem corrente a travessa desce/retorna. Ruptura libera energia — proteger.
- Velocidade: 0,3 rev/s (perfil TORQUE) = 1,5 mm/s (a máquina antiga com 2 mm/volta dava 0,6 mm/s). Os passos/mm mudam: 800 passos/rev ÷ 5 mm = 160 passos/mm, **nova calibração** (não reutilizar constantes do TR8).

## Laço de carga (críticos)
- NÃO plástico: colunas/tirantes (barra roscada M12 classe 8.8 ou perfil de alumínio 3030/4040), cabeçotes de apoio dos mancais, travessa na região das castanhas e pinos de garra. Aço: 3 kN em M12 (~84 mm²) = ~36 MPa, folgado.
- Plástico só em compressão ou como carcaça (tampas, suportes de motor, guias de cabo, caixa base).
- Mancal 6000-2RS NÃO suporta axial (deep groove, carga axial ~1/4 da radial, 2RS não é pensado pra isso): serve só de apoio radial na ponta livre.
- Axial: ponta fixa com par de rolamentos de contato angular (BK12 ou BF12 com 2 x 7001/7201). Como a carga inverte (tração e compressão), a ponta fixa precisa travar nos dois sentidos (par oposto) — fixar o fuso na ponta do motor, deixar a outra ponta livre (BF12).
- Sincronismo: 2 drivers com o mesmo STEP/DIR (ligados em paralelo no Arduino, drivers idênticos, mesma corrente). Correia GT2 entre fusos = mais peça e folga; só se houver perda de sincronismo.
- Anti-racking: castanhas SFU têm flange; NÃO usar os fusos como guia. Adicionar 2 hastes lisas Ø12 (retificadas) com 4 bucha LM12UU (ou buchas de bronze) na travessa, entre os fusos ou nas laterais.

## Garras
- Tração: clevis/pino (Ø8 pino de aço, CP com furo) + cunha para o CP padrão; troca por 2 parafusos M8 no adaptador.
- Compressão: 2 pratos planos de aço/alumínio Ø60-80 mm; um com assento esférico (esfera de aço Ø12 em cavidade) p/ compensar paralelismo.
- Troca: adaptador rosqueado M12 na célula e na travessa; rosca fêmea no inserto metálico, não no plástico.

## Peças extras (BR)
Barras roscadas M12 (4x), porcas+arruelas, 2 hastes retificadas Ø12 + 4 LM12UU, 2 pares BK12/BF12 + rolamentos 7001, 2 acoplamentos (comprados), 2 drivers TB6600 + fonte 24 V 10 A, final de curso x4, botão de emergência, perfil 3030 (se alumínio), pino Ø8 de aço, esfera Ø12.

## Peças impressas
- Caixa base eletrônica (PETG, 3 paredes, 20% grade; ASA se quente).
- Suportes de motor, tampas, guias (PETG, 4 paredes, 30%).
- Chapa de travessa (se plástico, só alojamento; carga em chapa de aço/alumínio de 6 mm).
- Pratos de compressão auxiliares (PETG, 100% preenchimento, deitados).
- Orientação: camadas paralelas à carga cisalhante; nada de camadas perpendiculares ao eixo em suporte de mancal.

## Esboço (ASCII)
```
 cab. sup. (aço) ===========================  <- tirantes M12
   |  [célula S]                               |
   | === travessa (castanhas) ===  <- zona tração (acima) / compressão (abaixo)
   |  [garra]  ...
 cab. inf. (aço)  [motores acima/abaixo]
 =========== base impressa (eletrônica por baixo)
 curso útil ~300 mm, entre-colunas ~160-200 mm, fusos 450-500 mm
```

## Perguntas em aberto
1. Comprimento dos fusos e usinagem das pontas (12 mm?) — confirmar o pedido.
2. A célula é mesmo tipo S (tração+compressão)? Foto/etiqueta.
3. Altura útil: o CP maior que se pretende testar (define curso).
