from verify import diff, LINES
ALT = {
 "🎶 SATB choir": ["SOPRANO","ALTO","TENOR","BASS"],
 "🎶 orchestra sections": ["STRINGS","WOODWIND","BRASS","PERCUSSION"],
 "🏜️ Four Corners": ["UTAH","COLORADO","ARIZONA","NEWMEXICO"],
 "🐉 Four Symbols": ["AZUREDRAGON","WHITETIGER","BLACKTORTOISE","VERMILIONBIRD"],
 "🐉 classical elements": ["EARTH","FIRE","WATER","AIR"],
 "🐷 Three Little Pigs": ["STRAW","STICKS","BRICKS","WOLF"],
 "💻 WASD": ["W","A","S","D"],
 "🎮 Xbox buttons": ["A","B","X","Y"],
 "⚽ Barca MSN": ["MESSI","SUAREZ","NEYMAR","XAVI"],
 "👸 card suits": ["HEARTS","DIAMONDS","CLUBS","SPADES"],
 "🪷 Char Dham": ["BADRINATH","DWARKA","PURI","RAMESWARAM"],
 "🏛️ DC quadrants": ["NW","NE","SE","SW"],
 "🖼️ TMNT": ["LEONARDO","MICHELANGELO","DONATELLO","RAPHAEL"],
 "⭐ planets": ["MERCURY","EARTH","SUN","MOON"],
 "🏜️ US states alt": ["MONTANA","KANSAS","WYOMING","UTAH"],
}
for name, ws in ALT.items():
    hits=[]
    for w in ws:
        m=[(LINES[i] or "Ø",d) for i in range(len(LINES)) if (d:=diff(w,LINES[i]))]
        hits.append(f"{w}:{m[0][0]}{m[0][1][0]}{m[0][1][1]}" if m else f"{w}:—")
    n=sum("—" not in h for h in hits)
    print(f"{n}/4  {name}: {', '.join(hits)}")

