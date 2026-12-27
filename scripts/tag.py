# graffiti tag logo: bouncing letters, italic slant, drop shadow, paint drips
G = {
'F':["######","##    ","##### ","##    ","##    ","##    "],
'R':["##### ","##  ##","##### ","## ## ","##  ##","##  ##"],
'E':["######","##    ","##### ","##    ","##    ","######"],
'K':["##  ##","## ## ","####  ","####  ","## ## ","##  ##"],
'I':["####"," ## "," ## "," ## "," ## ","####"],
'T':["######","  ##  ","  ##  ","  ##  ","  ##  ","  ##  "],
'N':["##  ##","### ##","######","## ###","##  ##","##  ##"],
'S':[" #####","##    "," #### ","    ##","    ##","##### "],
}
WORD="FREE KITTENS"
BOUNCE=[0,1,0,1,None,1,0,1,0,1,0,1]
DRIPS={1:[(0,3)],3:[(0,2)],7:[(3,4)],10:[(5,2)]}  # letter index -> [(col in glyph, length)]
H=6; TOP=1; ROWS=H+TOP+5
def build():
    grid={}
    x=0; drips=[]
    for i,ch in enumerate(WORD):
        if ch==" ": x+=4; continue
        g=G[ch]; w=len(g[0]); b=BOUNCE[i]
        for r,line in enumerate(g):
            for cx,p in enumerate(line):
                if p=="#": grid[(r+b,x+cx)]=True
        for (dc,ln) in DRIPS.get(i,[]):
            drips.append((H+b,x+dc,ln))
        x+=w+2
    # slant: shift each row right by how far it is from the bottom
    span=H+1
    sl=lambda r:(span-r)
    mask={(r,c+sl(r)) for (r,c) in grid}
    drip={}
    for (r0,c,ln) in drips:
        for k in range(ln):
            r=r0+k; drip[(r,c+sl(r0-1))]=("▌" if k<ln-1 else "▘")
    shadow={(r+1,c+1) for (r,c) in mask}-mask
    width=max(c for _,c in mask|shadow|set(drip))+1
    height=max(r for r,_ in mask|shadow|set(drip))+1
    return mask,shadow,drip,width,height
