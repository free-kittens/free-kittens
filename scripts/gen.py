# Builds README.md, the free-kittens profile: an ANSI .nfo that GitHub shows
# in colour inside an ```ansi code block. Run: python3 scripts/gen.py
import itertools
import json
F = {
'F':["█████","█    ","████ ","█    ","█    "],
'R':["████ ","█   █","████ ","█  █ ","█   █"],
'E':["█████","█    ","████ ","█    ","█████"],
'K':["█   █","█  █ ","███  ","█  █ ","█   █"],
'I':["███"," █ "," █ "," █ ","███"],
'T':["█████","  █  ","  █  ","  █  ","  █  "],
'N':["█   █","██  █","█ █ █","█  ██","█   █"],
'S':[" ████","█    "," ███ ","    █","████ "],
' ':["   "]*5,
}
E="\x1b["
R=E+"0m"
def c(code,s): return f"{E}{code}m{s}{R}"
word="FREE KITTENS"
rows=["  ".join(F[ch][i] for ch in word) for i in range(5)]
# shade: top rows bright, bottom rows dim, like the reference
shades=["1;37","1;35","0;35","0;35","0;34"]
W=96
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tag import build
mask,shadow,drip,tw,th=build()
shades=["1;37","1;37","1;35","1;35","0;35","0;35","0;35"]
logo=[]
pad=(W-tw)//2
for r in range(th):
    cells=[]
    for col in range(tw):
        if (r,col) in mask: cells.append((shades[min(r,len(shades)-1)],"█"))
        elif (r,col) in drip: cells.append(("1;35",drip[(r,col)]))
        elif (r,col) in shadow: cells.append(("0;34","▒"))
        else: cells.append((None," "))
    out=""
    for k,grp in itertools.groupby(cells,key=lambda t:t[0]):
        txt="".join(t[1] for t in grp)
        out+=txt if k is None else c(k,txt)
    logo.append((" "*pad+out).rstrip())
def center(s,vis):
    return " "*((W-vis)//2)+s
top_vis="╲  ╲  ────════░▒▓"+"█"*40+"▓▒░════────  ╱  ╱"
top=(c("0;35","╲  ╲  ")+c("0;34","────════")+c("0;35","░▒▓")+c("0;34","█"*40)+c("0;35","▓▒░")+c("0;34","════────")+c("0;35","  ╱  ╱"))
mid1=c("0;34","╲ ╲")+" "*10+c("0;35","╲")+" "*9+c("1;35","=^.^=")+" "*9+c("0;35","╱")+" "*10+c("0;34","╱ ╱")
mid1_vis=3+10+1+9+5+9+1+10+3
mid2=c("0;34","╱ ╱")+" "*10+c("0;35","╱")+" "*9+c("1;35","=^.^=")+" "*9+c("0;35","╲")+" "*10+c("0;34","╲ ╲")
tag="est. 2019   ┼   freekittens.dev"
bot=c("0;34","────════")+c("0;35","▓▒░")+"   "+c("1;37","est. 2019")+"   "+c("1;35","┼")+"   "+c("1;37","freekittens.dev")+"   "+c("0;35","░▒▓")+c("0;34","════────")
bot_vis=8+3+3+len(tag)+3+3+8
rule="═"*96
def field(k,v,col="1;37"): return c("2;37",f"{k:<8}:")+" "+c(col,v)
def row(k1,v1,k2,v2,col2="1;37"):
    left=field(k1,v1); lv=10+len(v1)
    return "  "+left+" "*(38-lv)+field(k2,v2,col2)
repos=[
("terraform-provider-njalla","go","njalla dns for opentofu / terraform"),
("dirigera-exporter","python","ikea dirigera hub -> prometheus"),
("huawei-b525-exporter","go","huawei b525 router -> prometheus"),
("yr-api-metrics","python","yr.no weather -> prometheus"),
("promtail-syslog","docker","remote syslog -> grafana loki"),
("thelounge-theme-vt100","css","green & amber vt100 for the lounge"),
("thelounge-theme-better-solarized-dark","css","better solarized dark for the lounge"),
("sig","awk","a signature, in awk"),
]
lines=["```ansi",""]
lines.append(center(top,len(top_vis)))
lines.append(center(mid1,mid1_vis))
lines.append("")
lines+=logo
lines.append("")
lines.append(center(mid2,mid1_vis))
lines.append(center(bot,bot_vis))
lines.append("")
lines.append(c("0;34",rule))
lines.append(row("HANDLE","panther","SINCE","1992"))
lines.append(row("WEB","mahoney.nu","STATUS","homelab / exporters / dns-as-code","0;35"))
lines.append(c("0;34","══")+c("0;35","[ ")+c("1;35","RELEASES")+c("0;35"," ]")+c("0;34","═"*(96-14)))
for n,l,d in repos:
    lines.append("  "+c("1;37",f"{n:<40}")+c("0;35",f"{l:<8}")+c("0;37",d))
lines.append(c("0;34","══")+c("0;35","[ ")+c("1;35","GREETZ")+c("0;35"," ]")+c("0;34","═"*(96-12)))
lines.append("")
lines.append("  "+c("1;37","o11y unicorns")+c("0;35","  ┼  ")+c("1;37","parra crew")+c("0;35","  ┼  ")+c("1;37","ray's refugees")+c("0;35","  ┼  ")+c("1;37","cdc countryclub"))
lines.append("")
lines.append(c("0;34","─"*96))
foot_l="  free-kittens.nfo"; foot_r="sweden // purr // eof  "
lines.append(c("2;37",foot_l+" "*(96-len(foot_l)-len(foot_r))+foot_r))
lines.append("```")
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"README.md"),"w").write("\n".join(lines)+"\n")
