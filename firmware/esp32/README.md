# Firmware ESP32 (ESP32 + FluidNC/GRBL)
STEP/DIR/EN ativos em nível baixo (ânodo comum nos DM556): sinais invertidos.

Mapa de pinos (de eletronica/pcb/gen_v3_1.py):
| Função | GPIO |
|---|---|
| STEP1/DIR1/EN1 | 25 / 26 / 27 |
| STEP2/DIR2/EN2 | 14 / 12 / 13 |
| SDA / SCL (LCD I2C) | 32 / 33 |
| END1 / STOP / END2 | 23 / 22 / 21 |
| Encoder SW / DT / CLK | 19 / 18 / 5 |
| HX711 DT / SCK | 16 / 4 |
