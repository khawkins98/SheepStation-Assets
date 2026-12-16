"""Finder glyphs. Coordinates in each pair are for large and small grids."""
def draw(kind, n, box, row, shell):
    large = n == 32
    def grid(big, small):
        return big if large else small
    def lines(x, y, pattern):
        for j, ink in enumerate(pattern.split()):
            row(x,y+j,ink)
    def frame(big, small):
        shell(*grid(big,small))
    def fill(big, small, ink):
        box(*grid(big,small),ink)
    def check(x,y,sx,sy):
        if large:
            for i in range(9):
                row(x+11-i,y+1+i,'lgg')
            for i in range(4):
                row(x+i,y+6+i,'cgg')
        else:
            lines(sx,sy,'ddddddl dddddlg gdddgg ggdgg dggg ddg')
    def page():
        x,y,r,b,fold=grid((4,1,26,30,6),(2,0,13,15,4))
        box(x,y,r,b,'#')
        box(x+1,y+1,r-1,b-1,'w')
        box(r-1,y+fold+1,r-1,b-1,'s')
        box(x+1,b-1,r-1,b-1,'s')
        for j in range(fold):
            row(r-fold,y+j,'#'+'s'*j+'#'+'.'*(fold-j-1))
        box(r-fold,y+fold,r,y+fold,'#')
    if kind=='SheepDisk':
        frame((3,1,28,30),(1,0,14,15))
        fill((5,3,25,21),(3,2,12,10),'d')
        for big,small,ink in [
            ((6,4,16,16),(4,3,7,7),'c'), ((6,18,16,20),(4,9,7,9),'a'),
            ((18,4,24,10),(9,3,11,5),'o'), ((18,12,24,20),(9,7,11,9),'g')]:
            fill(big,small,ink)
        if large:
            box(6,4,16,4,'w')
            box(6,5,6,16,'w')
            box(18,4,24,4,'y')
            box(18,12,24,12,'l')
            box(6,24,25,26,'b')
            row(7,25,'kkkkkkkkkkkkkbbbgg')
        else:
            row(3,12,'kkkkkkkbgg')
    elif kind=='SheepShell':
        frame((0,4,31,26),(0,2,15,13))
        fill((2,6,28,23),(2,4,13,11),'d')
        if large:
            row(3,7,'wssmmmmmmmmmmmmmmmmmmmmmm')
            lines(5,10,'ggc dggc ddggc dddggc ddddggc dddggc ddggc dggc ggc')
            box(14,18,22,19,'y')
        else:
            lines(3,5,'gc dgc ddgc dgc gc')
            row(8,10,'yyy')
    elif kind in ('ScriptDeck','Script'):
        if kind=='Script':
            page()
        else:
            frame((2,5,24,30),(0,2,12,15))
            frame((6,1,28,26),(2,0,14,13))
        fill((8,9,23,23),(4,5,11,11),'d')
        if large:
            lines(9,4,'aaammmmmmm aggmmmmmmm')
            for j in range(11):
                x=abs(5-j)//2
                row(10+x,11+j,'cc')
                row(20-x,11+j,'cc')
            row(14,15,'gggg')
            row(14,17,'yyg')
        else:
            row(4,2,'aamm')
            lines(4,6,'ddcddcdd dcddddcd cddyyddc dcddddcd ddcddcdd')
    elif kind=='SheepCommander':
        frame((0,3,14,26),(0,1,6,13))
        frame((17,3,31,26),(9,1,15,13))
        for x in grid((2,19),(1,10)):
            width=grid(10,4)
            box(x,grid(6,3),x+width,grid(21,10),'d')
            for j in grid((7,10,19),(4,9)):
                row(x+1,j,'c'*(width-1))
        if large:
            lines(7,11,'dddddddddddg dddddddddddgg kllllllllllggg kgggggggggggggg kttttttttttggg dddddddddddgg dddddddddddg')
        else:
            lines(3,5,'dddddg kllllgg kggggggg dddddgg dddddg')
    elif kind in ('SheepArchive','SheepPkg'):
        frame((2,6,29,28),(1,3,14,14))
        frame((0,3,31,10),(0,1,15,5))
        fill((5,12,25,25),(3,6,12,12),'d')
        if kind=='SheepArchive':
            fill((12,4,18,24),(6,2,9,11),'k')
            for i in range(grid(7,4)):
                row(grid(13,6)+i%2,grid(5,2)+2*i,grid('yyoo','yo'))
            frame((12,17,19,24),(6,9,10,12))
            fill((14,20,16,22),(7,10,8,10),'k')
        else:
            fill((6,5,23,7),(3,3,11,3),'b')
            check(8,13,4,7)
    elif kind in ('SheepEdit','PressCheck','PressView'):
        page()
        if kind=='SheepEdit':
            for j in grid((5,9,13,17,21,25),(3,5,7,9,11,13)):
                row(grid(7,4),j,grid('aaabbbbbbb','abbb'))
            for j in range(grid(18,9)):
                row(grid(26,13)-j,grid(6,3)+j,grid('#yyo#','#yo'))
            if large:
                lines(8,24,'#ws# #s# ##')
            else:
                row(5,12,'##')
        else:
            for i,c in enumerate('croy'):
                x=grid(7,3)+i*grid(4,2)
                box(x,grid(10,6),x+grid(3,1),grid(14,7),c)
            fill((6,16,24,27),(3,8,12,14),'d')
            if kind=='PressCheck':
                check(8,16,4,8)
            else:
                if large:
                    lines(8,18,'ddddccccccc ddcwwwkkwwwcc dcwwkaaaakwwc cwwkaaccakwwwc dcwwkaaakwwwc ddcwwwkkwwwcc ddddccccccc')
                else:
                    lines(3,9,'dddcccc cwkaakwww dwwkkwww ddccccc')
    elif kind in ('Scout','TimeCapsule'):
        cx,cy,r=grid((12,12,11),(6,6,5)) if kind=='Scout' else grid((15,15,14),(7,7,7))
        if kind=='Scout':
            for i in range(grid(10,6)):
                row(grid(17,7)+i,grid(20,10)+i,grid('#mwbk#','#mb#'))
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                distance=(x*x+y*y)**0.5
                if distance>r+0.35: continue
                ink='d'
                if distance>r-.75: ink='#'
                elif distance>r-grid(3,2): ink='w' if x+y<0 else 'm'
                elif kind=='Scout': ink='a' if y>x else 'c'
                row(cx+x,cy+y,ink)
        if kind=='Scout':
            if large:
                lines(6,6,'cccwww ccww cww ww')
                lines(14,13,'c ccc ccccc ccc c')
            else:
                row(4,5,'ww')
        else:
            box(cx,grid(7,4),cx+grid(1,0),cy,'w')
            for j in range(grid(6,3)):
                row(cx+j,cy+j,grid('yy','y'))
            if large:
                lines(3,2,'####### #gggg# #ggg# #gggg# #gg#gg# #g#d#gg# ##ddd##')
            else:
                lines(0,0,'#### #gg# #ggg# ##')
    elif kind in ('SheepFetch','WaveDeck'):
        frame((1,21,30,29),(0,10,15,14))
        fill((4,23,26,25),(2,12,12,12),'d')
        if kind=='SheepFetch':
            fill((10,1,20,16),(5,0,10,7),'#')
            fill((11,2,19,15),(6,1,9,7),'a')
            fill((12,2,16,14),(6,1,7,7),'c')
            fill((4,11,26,11),(2,5,13,5),'#')
            for j in range(grid(12,6)):
                t=grid(11,5)-j
                row(grid(15,7)-t,grid(12,6)+j,'#'+'c'*t+'a'*t+'#')
        else:
            for x in grid((5,21),(2,11)):
                box(x,grid(6,3),x+grid(4,1),grid(17,8),'#')
            fill((5,4,25,10),(2,2,12,4),'#')
            fill((6,5,24,8),(3,3,11,3),'c')
            for x in grid((1,17),(0,9)):
                frame((x,13,x+9,20),(x,6,x+4,10))
                box(x+1,grid(15,7),x+grid(6,2),grid(18,8),'g')
            row(grid(5,3),grid(24,12),grid('gcgcgccgggcggggcggg','gcggcgg'))
    else:
        raise ValueError(kind)

kinds = ['SheepDisk','SheepShell','ScriptDeck','SheepCommander','SheepArchive',
         'SheepPkg','SheepFetch','TimeCapsule','SheepEdit','Scout','WaveDeck',
         'PressCheck','PressView']
