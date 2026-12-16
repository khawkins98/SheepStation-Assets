"""Contact sheet with native grids and a magnified view of each mask."""
from draw import icon,render,colors
from family import kinds
import sys
from pathlib import Path
items=['Desk','Monitor']+kinds+['Score','Script','SheepUpdate']
w=816
pixels=[list(('w'*204+'b'*204)*2) for _ in range(w)]
for i,name in enumerate(items):
    for size,x in [(32,6),(16,44)]:
        src=icon(name,size)
        for start in range(0,w,204):
            for scale,dx in [(1,x),(2,76+(size==16)*80)]:
                for j,line in enumerate(src):
                    for k,c in enumerate(line):
                        if c=='.': continue
                        ink=('w#'[colors[c][2]] if start>=408 else c)
                        for a in range(scale):
                            y=(i%10)*80+8+j*scale+a
                            left=start+dx+k*scale
                            pixels[y][left:left+scale]=[ink]*scale
    if i%10==9 or i==len(items)-1:
        Path(sys.argv[1]+str(i//10)+'.png').write_bytes(render(pixels,1))
        pixels=[list(('w'*204+'b'*204)*2) for _ in range(w)]
