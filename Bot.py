import urllib.request, urllib.parse, json, os
T=os.environ["TOKEN"];C=os.environ["CHAT_ID"]
def e(m):
 u=f"https://api.telegram.org/bot{T}/sendMessage";d=urllib.parse.urlencode({"chat_id":C,"text":m}).encode();urllib.request.urlopen(u,d,timeout=10)
r=urllib.request.Request("https://api.exchange.coinbase.com/products/PAXG-USD/candles?granularity=900",headers={"User-Agent":"Mozilla/5.0"})
D=json.loads(urllib.request.urlopen(r,timeout=15).read());v=[]
for x in D: v.append({"h":float(x[2]),"l":float(x[1]),"c":float(x[4])})
v.reverse();p=v[-1]["c"];R=max(z["h"] for z in v[-96:]);S=min(z["l"] for z in v[-96:]);M=max(z["h"] for z in v[-20:-1]);m=min(z["l"] for z in v[-20:-1])
def pl(a,s,t): return (a+(a-s)*1.5,a+(a-s)*2.5,a+(a-s)*4) if t=="C" else (a-(s-a)*1.5,a-(s-a)*2.5,a-(s-a)*4)
if p>M:
 s=m-1.5;t1,t2,t3=pl(p,s,"C");e(f"COMPRA XAUUSD Precio {p:.2f} Entrada {p:.2f} SL {s:.2f} TP1 {t1:.2f} TP2 {t2:.2f} TP3 {t3:.2f}")
elif p<m:
 s=M+1.5;t1,t2,t3=pl(p,s,"V");e(f"VENTA XAUUSD Precio {p:.2f} Entrada {p:.2f} SL {s:.2f} TP1 {t1:.2f} TP2 {t2:.2f} TP3 {t3:.2f}")
else:
 sc=S-5;a1,a2,a3=pl(S,sc,"C");sv=R+5;b1,b2,b3=pl(R,sv,"V");e(f"ZONAS XAUUSD Precio {p:.2f} COMPRA en {S:.2f} SL {sc:.2f} TP1 {a1:.2f} TP2 {a2:.2f} TP3 {a3:.2f} Faltan {p-S:.2f} VENTA en {R:.2f} SL {sv:.2f} TP1 {b1:.2f} TP2 {b2:.2f} TP3 {b3:.2f} Faltan {R-p:.2f}")
