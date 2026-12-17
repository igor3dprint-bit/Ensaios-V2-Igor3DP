# Máquina de Tração v2 — Concepção (2026-12-12)

Base técnica: nota do vault [[13 - Projeto Máquina Universal (Tração + Compressão)]].

## 1. Conceito
- Corpo rígido solto + 1 tampa. Sem dobradiça no caminho de carga.
- Transporte: corpo deitado dentro da tampa (tampa = maleta).
- Operação: tirar a tampa, virar (4 pés TPU para baixo) = base. Levantar o corpo à mão e encaixar em pé.
- Carga do ensaio fecha dentro do quadro. Base e tampa não carregam força.

## 2. Corpo (estrutura)
| Item | Definição |
|---|---|
| Quadro | Perfil 2020, retângulo 400 alt x 250 larg (externo) |
| Colunas | 2x 2020 verticais (só tração axial, ~6 MPa a 1,8 kN) |
| Travessa sup. | 2x 2020 empilhados + chapa aço 6 mm entre eles (carga passa no aço) |
| Base do corpo | 1x 2020 + chapa aço 6 mm com mancais BK12 |
| Alça | No topo, para levantar (corpo ~8-10 kg) |

## 3. Mecanismo
- 2 fusos SFU1605 (Ø16, passo 5), no plano do quadro.
- Ponta fixa BK12 embaixo (trava axial nos 2 sentidos), ponta livre BF12 em cima.
- Travessa móvel com 2 castanhas flangeadas + 2 guias Ø12 com LM12UU (anti-racking).
- Acionamento: 2 NEMA23 Minebea 23KM-K144 (1,25 N·m versão B / 1,05 N·m versão U; eixo Ø6,35 padrão) + 2 DM556 **deitados na base do corpo**, correia GT2 fechada nos 2 fusos (sincronismo mecânico, ganha ~100 mm de curso). Reduzir 1:2 se faltar torque.
- Célula de carga tipo S 200 kg presa ao centro da travessa superior.
- Garras: clevis/pino Ø8 (tração) e pratos Ø60-80 c/ assento esférico (compressão), troca por rosca M12.

## 4. Limites
- Estrutura projetada para 3 kN. Software limita em 1,8 kN (~184 kgf).
- Velocidade ~1,5 mm/s. 160 passos/mm (800 passos/rev ÷ 5 mm) — calibrar de novo.
- Curso útil alvo: ≥ 200 mm (o rascunho do Sculta deu só 99 mm).

## 5. Base / tampa
- Tampa única, laranja e preto, 4 pés TPU virados para dentro.
- 2 pinos-guia + 2 travas rápidas (fecho de mala) prendem o corpo em pé.
- Eletrônica: placa ESP32 v3.3 (dupla face, 82x62) (`Desktop\Placa ESP32 Tracao`), 2x DM556, fonte 24 V 10 A.

## 6. Cabos
- Fios com folga de trabalho, passando por 1 furo na carcaça.
- Prensa-cabo ou passa-fio de borracha + braçadeira interna (alívio de tração).

## 7. Segurança
- Botão de emergência, 4 fins de curso (2 por zona).
- Fuso de esferas não autotrava: freio por corrente de retenção; nunca desligar com carga.
- Proteção transparente na frente (ruptura libera energia).

## 8. Próximos passos
1. Datasheet real de cada peça comprada (NEMA23, SFU1605+castanha, BK12/BF12, LM12UU, célula S, 2020, polias/correia GT2) → tabela com fonte.
2. Modelar no Sculta com a tabela (detalhe real, nada de caixas). Blender só visualiza.
3. Checar: curso ≥ 200 mm, interferência zero, corpo cabe deitado na tampa.
4. Projetar a tampa a partir do corpo pronto.

## Em aberto
- Furo central do 2020: 5,5 mm? (confirmar)
- ~~Furo do acoplador / eixo real do motor (6,35 ou 8).~~ Datasheet 23KM-K: Ø6,35 padrão (Ø8 é opção). Confirmar com paquímetro. Ver nota 14 Motores e Drivers. Redução 1:2 obrigatória (direto sem margem de torque).
- Dimensões externas finais da tampa.
