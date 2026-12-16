"""Sheep Update. Platinum switch plate, flying sheep and ascending arrow."""
def courier(n):
    rows=[list('.'*n) for _ in range(n)]
    def stamp(x,y,art):
        for j,line in enumerate(art.split()):
            for i,c in enumerate(line):
                if c!='.':
                    rows[y+j][x+i]=c

    # A thin cast-metal face, lit from above and left. The switch is recessed.
    for y in range(n):
        for x in range(n):
            key='w01s23m45'[min(8,(2*x+y)*9//(3*n))]
            if x==1 or y==1:key='w'
            if x==n-2 or y==n-2:key='6'
            if x in (0,n-1) or y in (0,n-1):key='X'
            rows[y][x]=key
    if n==32:
        stamp(1,24,"""
        666666666666666666666666666666
        wwwwwwwwwwwwwwwwwwwwwwwwwwwww6
        000000000000665555555555555556
        0000000000005s1111111111111116
        0s11111111115s1111111111111116
        0555555555555s1111111111111116
        666666666666666666666666666666
        """)
        # Rim catches the light behind the face.
        stamp(11,2,"""
        .....aaaaaa
        ...acwwwwwca
        ..awwccccccca
        .awcchhyhyhhca
        .accccccccccca
        acsccccccccccca
        accccccccccccca
        accccccccccccca
        .accccccccccca
        .accccccccccca
        ..acccccccccca
        ...accccccca
        .....aaaaa
        """)
        stamp(3,8,"""
        ....###X#hyy#
        ..##wppphhhyo#
        .#wwppppyyooyy#
        #ppppqphhyoyyyo#
        #p#ppppyoyyyoyyo#
        ##ppqppyyoyyoyyo#
        .#ppppqyyyyyyoo#
        .#qpqpqqyoyyoo#
        ..#qqqqqroooo#
        ...#rr#r#####
        ....##.#...
        """)
        stamp(11,4,"""
        .....#####
        ....#hyhyy###
        ...#yyyyyy#mb#
        ..#yyoyy#yy##
        .#mb#yyy#yyy#
        #sm6#oyyyyyyh##
        #66#oyyyyyyyh#b#
        .##..#oyyyyyh##
        ......#oyyy##
        .......####
        """)
        for x,y in [(5,17),(10,18),(15,16)]:
            stamp(x,y,"""
            .#b#
            #sm#
            #b##
            yo
            """)
        stamp(2,20,"""
        ..yh...yh
        .yh...yh
        o....o
        """)
        stamp(14,12,"""
        ...........#...
        ..........#c#..
        .........#cwa#.
        ........#cwcca#
        .......###caa###
        .........#caa#
        ........#cwa#
        .......#cwa#
        .....##cwaa#
        ..###ccaa##
        ##cccaa##
        #######
        """)
    else:
        stamp(1,12,"""
        66666666666666
        wwwwww55555556
        55555551111116
        """)
        stamp(2,1,"""
        ......aaa
        .....awwcaa
        ....ac#yyy#
        ..##c#yy#y##
        .#wpyb#yyyhb#
        #pppyyo#yy##
        #pqqyyyo##
        .#qrqoo#.a
        ..#b##b#aca
        .oy.oy..ca
        o..o..aaa
        """)
    return rows
