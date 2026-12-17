# Arquitetura
```mermaid
flowchart LR
  PSU[PSU 24V] --> LM[LM2596 5V]
  PSU --> D1[DM556 #1]
  PSU --> D2[DM556 #2]
  LM --> ESP[Placa ESP32]
  ESP --> D1 --> M1[NEMA23 #1]
  ESP --> D2 --> M2[NEMA23 #2]
  LC[Célula S 200kg] --> HX[HX711] --> ESP
  ES[Endstops / STOP] --> ESP
  ESP <--> LCD[LCD I2C]
  ENC[Encoder] --> ESP
  ESP <-->|USB serial| PC[App PC]
```
