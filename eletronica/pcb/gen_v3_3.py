# v3.1: placa dupla face caseira (laser), sem buffer. DM556 em anodo comum: borne 5V + PUL-/DIR-/ENA- direto no ESP32
# (firmware: STEP/DIR/EN ativos em nivel BAIXO). Rodar com o python do KiCad:
#   python gen_v3.py -> placa_v3.kicad_pcb
# Vias = fio passante soldado dos dois lados (sem metalizacao).
import pcbnew as P

FP = r"C:\Users\Igor\AppData\Local\Programs\KiCad\10.0\share\kicad\footprints"
import os
E = lambda k, d: float(os.environ.get(k, d))   # valores achados por iteracao com DRC
OUT = os.environ.get("OUT", "placa_v3.3.kicad_pcb")
MM = P.FromMM
XL = 21.5                   # fileira esquerda do ESP32
DX = XL - 20.5              # tudo a direita do buffer anda DX
W, H = round(81 + DX, 2), 62
SIG, PWR, CLEAR, DRILL, TDRILL = E("SIG",1.0), E("PWR",1.5), E("CLR",1.0), 1.0, 1.2
TPAD, PL, ZCLR, ZMIN = E("TPAD",3.0), E("PL",2.0), E("ZCLR",1.0), E("ZMIN",1.0)   # borne; pad 2.54 oval (comprimento, largura 2.0)
PCLR = E("PCLR", 1.0)   # folga entre pads vizinhos da fileira 2.54
VIA_DRILL, VIA_PAD = 0.8, E("VIA",2.0)
HX_ROW_SPACING = 26.0  # fileira GND..VCC ate fileira E+..B+ (medido pelo Igor)

ESP_L = ["EN","VP","VN","34","35","32","33","25","26","27","14","12","13","GND","VIN"]
ESP_R = ["23","22","TX0","RX0","21","19","18","5","17","16","4","2","15","GND","3V3"]
XR = round(XL + 25.4, 2)
Y0 = H - 38            # pino 15 a 2.44 mm da borda de baixo (USB para fora)
GPIO_NET = {"VIN":"+5V","GND":"GND","3V3":"+3V3",
            "25":"STEP1","26":"DIR1","27":"EN1","14":"STEP2","12":"DIR2","13":"EN2",
            "32":"SDA","33":"SCL","23":"END1","22":"STOP","21":"END2",
            "19":"ENC_SW","18":"ENC_DT","5":"ENC_CLK","16":"HX_DT","4":"HX_SCK"}
def L(n): return (XL, round(Y0 + 2.54 * ESP_L.index(n), 2))
def R(n): return (XR, round(Y0 + 2.54 * ESP_R.index(n), 2))

# bornes: coluna esquerda (fio sai pela esquerda) e direita (fio sai pela direita)
LX, RX = 6, W - 6
GAP = 0.5   # folga fisica entre corpos de bornes vizinhos (passo 10.66)
TY = [round(H - 4 - 5.08 * (9 - k) - GAP * (4 - k // 2), 2) for k in range(10)]   # 12.28 ... 58
LEFT = ["+5V","STEP1","DIR1","EN1","+5V","STEP2","DIR2","EN2","GND","+5V"]
RIGHT = ["END1","GND","STOP","GND","END2","GND","E+","E-","A-","A+"]
LEFT_TXT = ["5V","PUL-","DIR-","ENA-","5V","PUL-","DIR-","ENA-","GND","5V"]
RIGHT_TXT = ["END1","GND","STOP","GND","END2","GND","E+","E-","A-","A+"]

HXC = 58.5 + DX                      # centro das fileiras do HX711
HXA = round(Y0 + 35.56, 2)       # fileira GND,DT,SCK,VCC (alinhada com o 3V3 do ESP)
HXB = round(HXA - HX_ROW_SPACING, 2)   # fileira E+,E-,A-,A+,B-,B+
def hx(i, n, y): return (round(HXC + (i - (n - 1) / 2) * 2.54, 2), y)
HXA_NET = ["+3V3","HX_SCK","HX_DT","GND"]            # esquerda -> direita
HXB_NET = [None, None, "A+", "A-", "E-", "E+"]       # B+, B- sem ligacao
LCD = [(26 + DX + 2.54*i, 4.5) for i in range(4)]; LCD_NET = ["GND","+5V","SDA","SCL"]
ENC = [(52 + DX + 2.54*i, 4.5) for i in range(5)]; ENC_NET = ["ENC_CLK","ENC_DT","ENC_SW","+3V3","GND"]
LCD = [(round(x, 2), y) for x, y in LCD]; ENC = [(round(x, 2), y) for x, y in ENC]

NETPOS = {}
for i, n in enumerate(ESP_L): NETPOS[L(n)] = GPIO_NET.get(n)
for i, n in enumerate(ESP_R): NETPOS[R(n)] = GPIO_NET.get(n)
for y, a, b in zip(TY, LEFT, RIGHT): NETPOS[(LX, y)] = a; NETPOS[(RX, y)] = b
for i, n in enumerate(HXA_NET): NETPOS[hx(i, 4, HXA)] = n
for i, n in enumerate(HXB_NET): NETPOS[hx(i, 6, HXB)] = n
for p, n in zip(LCD + ENC, LCD_NET + ENC_NET): NETPOS[p] = n
C1X = round(16 + DX, 2)
NETPOS[(C1X, 4.5)] = "+5V"; NETPOS[(C1X + 2.5, 4.5)] = "GND"   # C1

T2 = ("TerminalBlock_Phoenix","TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal")
HD = lambda n: ("Connector_PinHeader_2.54mm", f"PinHeader_1x{n:02d}_P2.54mm_Vertical")
SK = lambda n: ("Connector_PinSocket_2.54mm", f"PinSocket_1x{n:02d}_P2.54mm_Vertical")
TNAME_L = ["J_DM1b","J_DM1a","J_DM2b","J_DM2a","J_5V"]
TNAME_R = ["J_END1","J_STOP","J_END2","J_CEL_E","J_CEL_A"]
# (ref, lib, footprint, rot, posicoes dos pads)
PARTS = ([(TNAME_L[k], *T2, 270, [(LX, TY[2*k]), (LX, TY[2*k+1])]) for k in range(5)] +
         [(TNAME_R[k], *T2, 90, [(RX, TY[2*k]), (RX, TY[2*k+1])]) for k in range(5)] +
 [("C1","Capacitor_THT","CP_Radial_D6.3mm_P2.50mm", 0, [(C1X, 4.5), (C1X + 2.5, 4.5)]),
  ("J_LCD", *SK(4), 90, LCD), ("J_ENC", *SK(5), 90, ENC),
  ("ESP_L", *SK(15), 0, [L(n) for n in ESP_L]), ("ESP_R", *SK(15), 0, [R(n) for n in ESP_R]),
  ("HX_A", *SK(4), 90, [hx(i, 4, HXA) for i in range(4)]),
  ("HX_B", *SK(6), 90, [hx(i, 6, HXB) for i in range(6)])])

# trilhas (net, pontos, camada). Escadas aninhadas: nada cruza na mesma face.
B, F = P.B_Cu, P.F_Cu
TRACKS = []
for net, pn, vx, ty in [("STEP1","25",19,TY[1]),("DIR1","26",17,TY[2]),("EN1","27",15,TY[3]),
                        ("STEP2","14",13,TY[5]),("DIR2","12",11,TY[6]),("EN2","13",9,TY[7])]:
    p = L(pn); TRACKS.append((net, [p, (vx, p[1]), (vx, ty), (LX, ty)], B))
for y in (TY[0], TY[4]):   # 5V comum dos DM556 pela face de cima (borne e soldavel em cima)
    TRACKS.append(("+5V", [(LX, y), (10, y)], F))
TRACKS += [
 ("+5V", [(LX,TY[9]),(17,TY[9]),(18.5,L("VIN")[1]),L("VIN")], B),
 ("+5V", [(LX,TY[9]),(10,TY[9]),(10,9),(13,9)], F),               # face de cima ate a via do C1
 ("+5V", [(13,9),(C1X,9),(C1X,7.5)], B),
 ("+5V", [(C1X,4.5),(C1X,7.5),(LCD[1][0],7.5),LCD[1]], B),           # C1 junto do LCD
 ("GND", [(C1X+2.5,4.5),LCD[0]], B),
 ("SDA", [L("32"),(LCD[2][0],L("32")[1]),LCD[2]], B),
 ("SCL", [L("33"),(LCD[3][0],L("33")[1]),LCD[3]], B),
 ("ENC_CLK", [R("5"),(38+DX,R("5")[1]),(38+DX,8),(ENC[0][0],8),ENC[0]], B),
 ("ENC_DT",  [R("18"),(40+DX,R("18")[1]),(40+DX,10),(ENC[1][0],10),ENC[1]], B),
 ("ENC_SW",  [R("19"),(42+DX,R("19")[1]),(42+DX,12),(ENC[2][0],12),ENC[2]], B),
 ("END1", [R("23"),(67+DX,R("23")[1]),(67+DX,TY[0]),(RX,TY[0])], B),
 ("STOP", [R("22"),(69.5+DX,R("22")[1]),(69.5+DX,TY[2]),(RX,TY[2])], B),
 ("END2", [R("21"),(48.8+DX,R("21")[1]),(48.8+DX,30.5),(70+DX,30.5),(70+DX,TY[4]),(RX,TY[4])], B),
 ("E+", [hx(5,6,HXB),(hx(5,6,HXB)[0],HXB+3.0),(72+DX,HXB+3.0),(72+DX,TY[6]),(RX,TY[6])], B),
 ("E-", [hx(4,6,HXB),(hx(4,6,HXB)[0],HXB+5.0),(70+DX,HXB+5.0),(70+DX,TY[7]),(RX,TY[7])], B),
 ("A-", [hx(3,6,HXB),(hx(3,6,HXB)[0],HXB+7.0),(68+DX,HXB+7.0),(68+DX,TY[8]),(RX,TY[8])], B),
 ("A+", [hx(2,6,HXB),(hx(2,6,HXB)[0],HXB+9.0),(66+DX,HXB+9.0),(66+DX,TY[9]),(RX,TY[9])], B),
 ("HX_DT",  [R("16"),(hx(2,4,HXA)[0],R("16")[1]),hx(2,4,HXA)], B),
 ("HX_SCK", [R("4"),(hx(1,4,HXA)[0],R("4")[1]),hx(1,4,HXA)], B),
 ("+3V3", [R("3V3"),hx(0,4,HXA)], B),
 ("+3V3", [(49+DX,HXA),(49+DX,9.5),(ENC[3][0],9.5)], F),          # face de cima ate a via do encoder
 ("+3V3", [(ENC[3][0],9.5),ENC[3]], B),
 ("GND",  [hx(3,4,HXA),(63.1+DX,56.4)], B),
]
# vias = fio passante: GND do ESP (meio das fileiras), 3V3 p/ face de cima, GND do HX711
VIAS = [("+5V",(13,9)), ("+3V3",(ENC[3][0],9.5)), ("GND",(33+DX,50)), ("+3V3",(49+DX,HXA)), ("GND",(63.1+DX,56.4))]
HOLES = [(2,2), (W-2,2), (13,H-1.4)]   # furos de alinhamento 1.0 mm (registro das faces)

LABELS = ([(t, 12.2, y, "L", 1.0) for t, y in zip(LEFT_TXT, TY)] +
          [(t, W-12.2, y, "R", 1.0) for t, y in zip(RIGHT_TXT, TY)] +
          [(t, x, 6.9, "C", 0.8) for t, (x, _) in zip(["GND","5V","SDA","SCL"], LCD)] +
          [(t, x, 6.9, "C", 0.8) for t, (x, _) in zip(["CLK","DT","SW","3V3","GND"], ENC)] +
          [("LCD", 29.8+DX, 1.6, "C", 1.0), ("ENCODER", 57.1+DX, 1.6, "C", 1.0), ("+", C1X-1.7, 4.5, "C", 1.4),
           ("ESP32", 33.2+DX, 45, "C", 1.4), ("USB", 33.2+DX, 60.8, "C", 1.2), ("TRACAO v3.3", 33.2+DX, 17, "C", 1.4),
           ("HX711", HXC, 46, "C", 1.4), ("VCC", hx(0,4,HXA)[0], HXA-2.5, "C", 0.8),
           ("E+", hx(5,6,HXB)[0], HXB+2.5, "C", 0.8)] +
          [(t, XL+2.3, L(t)[1], "L", 0.8) for t in ESP_L] +
          [(t, XR-2.3, R(t)[1], "R", 0.8) for t in ESP_R])

CHAMFER = 1.5
def chamfer(pts):
    out = [pts[0]]
    for p, q, r in zip(pts, pts[1:], pts[2:]):
        d1 = ((q[0]-p[0])**2 + (q[1]-p[1])**2) ** .5
        d2 = ((r[0]-q[0])**2 + (r[1]-q[1])**2) ** .5
        c = min(CHAMFER, d1/2, d2/2)
        out += [(q[0]-(q[0]-p[0])*c/d1, q[1]-(q[1]-p[1])*c/d1),
                (q[0]+(r[0]-q[0])*c/d2, q[1]+(r[1]-q[1])*c/d2)]
    return out + [pts[-1]]

BOTTOM_ONLY = {"ESP_L","ESP_R","HX_A","HX_B","C1","J_LCD","J_ENC"}  # corpo cobre o pad de cima
def key(v): return (round(P.ToMM(v.x), 2), round(P.ToMM(v.y), 2))

def build():
    b = P.BOARD(); b.SetCopperLayerCount(2)
    nets = {}
    def net(n):
        if n not in nets:
            nets[n] = P.NETINFO_ITEM(b, n); b.Add(nets[n])
        return nets[n]
    used = set(); KEEP = []
    for ref, lib, name, rot, targets in PARTS:
        fp = P.FootprintLoad(f"{FP}\\{lib}.pretty", name)
        fp.SetReference(ref); fp.Reference().SetVisible(False)
        fp.SetOrientationDegrees(rot); fp.SetPosition(P.VECTOR2I_MM(0, 0))
        off = sorted(key(p.GetPosition()) for p in fp.Pads())
        tg = sorted(targets)
        fp.SetPosition(P.VECTOR2I_MM(tg[0][0] - off[0][0], tg[0][1] - off[0][1]))
        for g in list(fp.GraphicalItems()):
            if g.GetLayer() == P.F_SilkS and ref != "U1": g.SetLayer(P.F_Fab)
        b.Add(fp)
        term = "Terminal" in lib
        for pad in fp.Pads():
            k = key(pad.GetPosition())
            assert k in NETPOS, (ref, k)          # pad caiu fora do lugar planejado
            used.add(k)
            if term:
                pad.SetShape(P.F_Cu, P.PAD_SHAPE_CIRCLE); pad.SetSize(P.F_Cu, P.VECTOR2I(MM(TPAD), MM(TPAD)))
            else:   # oval: estreito ao longo da fileira (folga entre pinos), comprido para fora dela
                pw = round((2.5 if ref == "C1" else 2.54) - PCLR, 3)
                sx, sy = (pw, PL) if ref == "C1" else (PL, pw)   # C1: pinos em x local; resto: em y local
                pad.SetShape(P.F_Cu, P.PAD_SHAPE_OVAL); pad.SetSize(P.F_Cu, P.VECTOR2I(MM(sx), MM(sy)))
            d = TDRILL if term else DRILL
            pad.SetDrillSize(P.VECTOR2I(MM(d), MM(d)))
            if NETPOS[k]: pad.SetNet(net(NETPOS[k]))
            if ref in BOTTOM_ONLY:   # sem anel em cima: o DRC so ve a ligacao que existe de verdade
                ls = P.LSET(); ls.AddLayer(P.B_Cu); ls.AddLayer(P.B_Mask); pad.SetLayerSet(ls)
                KEEP.append(k)
    assert used == set(NETPOS), set(NETPOS) - used
    for n, pts, layer in TRACKS:
        w = PWR if n in ("+5V", "GND") else SIG
        pts = chamfer(pts)
        for a, c in zip(pts, pts[1:]):
            if abs(a[0]-c[0]) + abs(a[1]-c[1]) < 1e-3: continue
            t = P.PCB_TRACK(b); t.SetLayer(layer); t.SetWidth(MM(w)); t.SetNet(net(n))
            t.SetStart(P.VECTOR2I_MM(*a)); t.SetEnd(P.VECTOR2I_MM(*c)); b.Add(t)
    for n, p in VIAS:
        v = P.PCB_VIA(b); v.SetPosition(P.VECTOR2I_MM(*p)); v.SetNet(net(n))
        v.SetWidth(MM(VIA_PAD)); v.SetDrill(MM(VIA_DRILL)); b.Add(v)
    for i, p in enumerate(HOLES, 1):
        fp = P.FOOTPRINT(b); fp.SetReference(f"ALIN{i}"); fp.Reference().SetVisible(False)
        pad = P.PAD(fp); pad.SetAttribute(P.PAD_ATTRIB_NPTH)
        pad.SetShape(P.F_Cu, P.PAD_SHAPE_CIRCLE); pad.SetSize(P.F_Cu, P.VECTOR2I(MM(1.0), MM(1.0)))
        pad.SetDrillSize(P.VECTOR2I(MM(1.0), MM(1.0))); pad.SetLayerSet(P.PAD.UnplatedHoleMask())
        fp.Add(pad); fp.SetPosition(P.VECTOR2I_MM(*p)); b.Add(fp)
    r = P.PCB_SHAPE(b); r.SetShape(P.SHAPE_T_RECT); r.SetLayer(P.Edge_Cuts)
    r.SetStart(P.VECTOR2I_MM(0, 0)); r.SetEnd(P.VECTOR2I_MM(W, H)); r.SetWidth(MM(0.15)); b.Add(r)
    # plano de GND nas duas faces; ilhas sem pad sao removidas
    for layer in (B, F):
        z = P.ZONE(b); z.SetLayer(layer); z.SetNet(net("GND"))
        z.SetLocalClearance(MM(ZCLR)); z.SetIslandRemovalMode(P.ISLAND_REMOVAL_MODE_ALWAYS)
        z.SetMinThickness(MM(ZMIN)); z.SetPadConnection(P.ZONE_CONNECTION_FULL)  # ponytail: cobre cheio, sem raio termico
        o = z.Outline(); o.NewOutline()
        for x, y in [(0.5,0.5),(W-0.5,0.5),(W-0.5,H-0.5),(0.5,H-0.5)]: o.Append(MM(x), MM(y))
        b.Add(z)
    for x, y in KEEP:   # sem cobre de cima em volta do furo dos pads so de baixo
        k = P.ZONE(b); k.SetIsRuleArea(True); k.SetLayer(F); k.SetDoNotAllowZoneFills(True)
        k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
        o = k.Outline(); o.NewOutline()
        for i in range(12):
            import math; a = math.pi * i / 6
            rr = (max(PL, 2.0) / 2 + ZCLR + 0.1) / math.cos(math.pi / 12)
            o.Append(MM(x + rr * math.cos(a)), MM(y + rr * math.sin(a)))
        b.Add(k)
    ds = b.GetDesignSettings()
    nc = ds.m_NetSettings.GetDefaultNetclass()
    nc.SetTrackWidth(MM(SIG)); nc.SetClearance(MM(CLEAR))
    nc.SetViaDiameter(MM(VIA_PAD)); nc.SetViaDrill(MM(VIA_DRILL))
    J = {"L": P.GR_TEXT_H_ALIGN_LEFT, "C": P.GR_TEXT_H_ALIGN_CENTER, "R": P.GR_TEXT_H_ALIGN_RIGHT}
    for t, x, y, al, sz in LABELS:
        tx = P.PCB_TEXT(b); tx.SetText(t); tx.SetLayer(P.F_SilkS)
        tx.SetPosition(P.VECTOR2I_MM(x, y)); tx.SetTextSize(P.VECTOR2I_MM(sz, sz))
        tx.SetTextThickness(MM(sz * 0.18)); tx.SetHorizJustify(J[al]); b.Add(tx)
    P.ZONE_FILLER(b).Fill(b.Zones())
    P.SaveBoard(OUT, b)
    # regras ficam no .kicad_pro: sem ele o kicad-cli usa folga padrao 0.2 mm
    import json
    json.dump({"meta": {"filename": os.path.basename(OUT)[:-10] + ".kicad_pro", "version": 1},
               "board": {"design_settings": {"rules": {"min_clearance": CLEAR, "min_track_width": SIG,
                         "min_via_diameter": VIA_PAD, "min_through_hole_diameter": VIA_DRILL}}},
               "net_settings": {"classes": [{"name": "Default", "clearance": CLEAR, "track_width": SIG,
                         "via_diameter": VIA_PAD, "via_drill": VIA_DRILL, "priority": 2147483647}], "meta": {"version": 3}}},
              open(OUT[:-10] + ".kicad_pro", "w"), indent=1)

build()
