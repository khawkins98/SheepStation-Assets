"""Original 16 and 32 pixel Finder artwork, rendered as integer-scale PNGs."""
from pathlib import Path
import zlib, struct, hashlib, json
ROOT=Path(__file__).resolve().parents[1]
# RGB cube channels run from zero to five. Each swatch also has an intentional
# fallback in the system 16-colour icon palette and one-bit Finder list view.
colors={
    '.':('000',0,0),'#':('111',15,1),'w':('555',0,0),'s':('444',12,0),
    'm':('333',13,0),'b':('222',14,1),'k':('112',15,1),'d':('123',14,1),
    'a':('234',6,1),'c':('344',7,0),'g':('343',8,0),'l':('453',1,0),
    'y':('542',1,0),'o':('432',2,0),'r':('422',3,1),'t':('233',9,1),
    'p':('544',12,0),'q':('533',11,0),'h':('554',0,0),
    'e':('322',14,1),'f':('122',14,1),'n':('433',13,0),'i':('443',12,0)
}
# The ten extra grays sit between the six steps of the regular RGB cube.
# Keys 0..9 denote highlights through deepest shade, not luminosity values.
colors['X']=('000',15,1)
for i,nibble in enumerate('edba875421'):
    colors[str(i)]=('gray-'+nibble,(0,12,12,13,13,13,14,14,15,15)[i],int(i>=5))

def channels(code):
    if code.startswith('gray-'):
        return (int(code[-1],16)*17,)*3
    return tuple(int(d)*51 for d in code)

def icon(kind,n):
    if kind=='SheepUpdate':
        from flight import courier
        return courier(n)
    pixels=[['.']*n for _ in range(n)]
    def box(x,y,r,b,ink):
        for row in pixels[y:b+1]:
            row[x:r+1]=[ink]*(r-x+1)
    def row(x,y,ink):
        pixels[y][x:x+len(ink)]=ink
    def shell(x,y,r,b):
        box(x+1,y,r-1,b,'#')
        box(x,y+1,r,b-1,'#')
        box(x+1,y+1,r-1,b-1,'b')
        box(x+1,y+1,r-2,b-2,'w')
        box(x+2,y+2,r-2,b-2,'m')
        box(x+2,y+2,r-3,b-3,'s')
    def wave(x,y,heights):
        for i,v in enumerate(heights):
            box(x+i,y-v,x+i,y+v,'t' if v else 'g')
            box(x+i,y-v,x+i,y+v//2,'g')
            if v: box(x+i,y-v,x+i,y-v,'c')
    def go(x,y):
        for j,r in enumerate(['#','#l#','#ggg#','#ggggc#','#ggg#','#g#','#']):
            row(x,y+j,r)
    if kind=='Desk' and n==32:
        box(4,28,8,29,'#');box(23,28,27,29,'#')
        shell(1,2,30,27)
        box(3,4,27,17,'w');box(3,4,26,16,'b')
        box(4,5,26,16,'#');box(5,6,25,15,'d')
        wave(6,11,[0,1,2,0,1,3,4,1,0,1,2,1,0,3,2,1,0,1,2,0])
        box(16,6,16,15,'o');row(15,6,'yyy');row(16,7,'y')
        box(4,19,19,24,'k')
        for x,t in [(5,19),(10,22),(15,20)]:
            box(x+1,19,x+1,24,'m')
            row(x,t,'www');row(x,t+1,'ooo');row(x,t+2,'bbb')
        go(22,18)
    elif kind=='Desk':
        shell(0,1,15,14)
        box(2,3,12,8,'d')
        wave(2,6,[0,1,2,0,1,0,2,1,0,1,0]);box(7,3,7,8,'o')
        row(2,10,'kookkkkg');row(2,11,'kkkookkgcg');row(2,12,'kookkkkg')
    elif kind=='Score':
        x,y,m,r,b=(4,1,20,26,30) if n==32 else (2,0,9,13,15)
        box(x,y,m,b,'#');box(x,y+r-m,r,b,'#')
        box(x+1,y+1,m-1,b-1,'w');box(x+1,y+r-m+1,r-1,b-1,'w')
        for d in range(1,r-m+1):
            box(m+1,y+d,m+d,y+d,'s')
            row(m+d,y+d,'#')
        box(m,y+r-m,r,y+r-m,'#')
        box(r-1,y+r-m+1,r-1,b-1,'s');box(x+1,b-1,r-1,b-1,'s')
        if n==32:
            for j in (5,8,11):
                row(7,j,'aag');box(11,j,17,j,'m')
            box(6,14,24,23,'d')
            wave(7,19,[0,1,2,3,1,0,2,1,0,1,3,2,0,1,2,1,0])
            box(14,15,14,22,'o')
            row(7,26,'aakkkkkkk');row(17,26,'oor')
        else:
            row(4,2,'aamm');row(4,4,'aamm')
            box(3,6,12,11,'d')
            wave(4,9,[0,1,2,0,1,0,2,0]);box(8,6,8,11,'o')
            row(4,13,'oommmmm')
    elif kind!='Monitor':
        from family import draw
        draw(kind,n,box,row,shell)
    elif n==32:
        box(10,22,21,29,'#');box(11,23,20,28,'m')
        shell(6,26,25,29)
        shell(1,2,30,23)
        box(3,4,27,18,'w');box(3,4,26,17,'b')
        box(4,5,26,17,'#');box(5,6,25,16,'d')
        for i in [9,15,21]:box(i,6,i,16,'t')
        for j in [9,13]:box(5,j,25,j,'t')
        for i,(y,z) in enumerate([(12,12)]*4+[(11,11),(10,10),(11,11),(12,12),(12,12),(9,11),(7,8),(9,13),(14,15),(12,13),(11,11),(10,10),(11,11)]+[(12,12)]*4):
            box(5+i,y,5+i,z,'g')
        row(5,20,'bbbbb');row(21,20,'bggb')
    else:
        shell(3,12,12,14)
        shell(0,1,15,12);box(2,3,12,9,'d')
        row(2,7,'ggggggdgdgg');row(8,8,'g')
        row(5,6,'gdggdg');row(7,5,'g');row(7,4,'g')
        row(10,10,'tg')
    assert all(len(line)==n for line in pixels)
    # Give the paper, package and instrument families distinct materials.
    if kind in ('Desk','Monitor','Score','TimeCapsule'):
        tones={'d':'f'}
    elif kind in ('SheepPkg','SheepArchive'):
        tones={'s':'i','m':'n','d':'e','w':'h'}
    elif kind in ('Script','ScriptDeck'):
        tones={'d':'e','c':'p','g':'y'}
    else:
        tones={}
    # A top-left reflection, a recessed display and a short cast shadow.
    # Work from the unshaded grid so no shadow can generate another one.
    def shade(x,y):
        c=tones.get(pixels[y][x],pixels[y][x])
        level=(x*2+y)*6//(3*n)
        if c=='.':
            if x>0 and y>n//2 and pixels[y-1][x-1]!='.':
                return '5' if n==32 else '4'
            if n==32 and x>1 and y>n*3//4 and pixels[y-2][x-2]!='.':
                return '3'
        if c=='i':
            return 'hhiin3'[level]
        if c=='e' and (x+y)<n and kind in ('SheepPkg','SheepArchive'):
            return 'n'
        if c=='#':
            return 'X' if x+y>=n else '8'
        if c=='s':
            return '01s23m'[level]
        if c=='m':
            return 's23m45'[level]
        if c=='b':
            return 'm4567#'[level]
        if c=='w' and kind in ('SheepEdit','Script','Score','PressCheck','PressView'):
            return 'ww001s'[level]
        if c in ('d','e','f') and y>0 and pixels[y-1][x] in ('b','#','w','s'):
            return '7'
        return c
    return [[shade(x,y) for x in range(n)] for y in range(n)]

def chunk(tag,data):
    return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data))

def render(rows,scale):
    n=len(rows)*scale
    stream=bytearray()
    for line in rows:
        scan=bytearray([0])
        for c in line:
            scan.extend(bytes([*channels(colors[c][0]),0 if c=='.' else 255])*scale)
        stream.extend(scan*scale)
    return (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',n,n,8,6,0,0,0))+
            chunk(b'IDAT',zlib.compress(stream,9))+chunk(b'IEND',b''))

if __name__=='__main__':
    manifest={'artist':'SheepStation project, original procedural artwork',
              'license':'Private development use. Redistribution license pending owner review.',
              'source':'tools/draw.py','palette':colors,'files':{}}
    from family import kinds
    for app,kind in [(app,app) for app in kinds+['SheepUpdate']]+[('ScriptDeck','Script'),('CueSheet','Desk'),('CueSheet','Score'),('SheepMonitor','Monitor')]:
        for n in (16,32):
            path=Path('masters')/app/f'{kind}-{n}.png'
            (ROOT/path).parent.mkdir(parents=True,exist_ok=True)
            data=render(icon(kind,n),32)
            (ROOT/path).write_bytes(data)
            manifest['files'][path.as_posix()]=hashlib.sha256(data).hexdigest()
    (ROOT/'artwork.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode('utf-8'))
