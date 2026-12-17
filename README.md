<table><tr>
<td align="center"><img src="https://github.com/igor3dprint-bit/Ensaios-V2-Igor3DP/blob/init/mecanica/referencias/conceito.jpg?raw=true" width="220"><br><sub>Conceito</sub></td>
<td align="center"><img src="https://github.com/igor3dprint-bit/Ensaios-V2-Igor3DP/blob/init/eletronica/pcb/renders/v3.3_perspectiva.png?raw=true" width="260"><br><sub>Placa v3.3</sub></td>
</tr></table>


# Ensaios V2 Igor3DP

<p align="center">
<img src="mecanica/referencias/conceito.jpg" width="220" alt="Conceito">
<img src="mecanica/referencias/estrutura_real.jpg" width="150" alt="Estrutura real">
<img src="eletronica/pcb/renders/v3.3_perspectiva.png" width="260" alt="Placa v3.3">
</p>

Máquina de ensaio de tração (e compressão) de filamento 3D, versão 2. Projeto aberto (CC BY-NC-SA 4.0).

## Especificações (docs/CONCEPCAO.md)
- Quadro de perfil 2020, 400 x 250 mm; 2 fusos SFU1605 (passo 5), travessa móvel com guias Ø12 + LM12UU.
- 2x NEMA23 Minebea 23KM-K144 + 2x DM556, correia GT2 1:2, 160 passos/mm (calibrar).
- Célula de carga S 200 kg + HX711. Limite de software 1,8 kN (estrutura 3 kN). ~1,5 mm/s. Curso alvo >= 200 mm.
- Eletrônica: ESP32 DevKit 30p, fonte 24 V 10 A, LM2596 para 5 V.
- Segurança: botão de emergência, 4 fins de curso, proteção transparente.

## Mapa de pastas
- `docs/` visão geral, arquitetura, segurança, concepção, motores e drivers
- `mecanica/` fotos de referência (conceito + estrutura real) e datasheets das peças
- `eletronica/pcb/` placa v3.3 (KiCad, gerador, DRC, arquivos de laser)
- `firmware/esp32/` código do ESP32
- `software/pc/` app desktop de leitura; `software/analise/` análise dos ensaios
- `estudos/` notas de estudo
- `bom/BOM.csv` lista de materiais

## Licença
Livre para usar, modificar e contribuir. Crédito a "Igor3DP" obrigatório. Uso comercial proibido. Derivados sob a mesma licença. Texto completo em `LICENSE` (CC BY-NC-SA 4.0).
