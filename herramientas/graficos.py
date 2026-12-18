# Genera los SVG provisionales (más cuidados) y prompts_imagenes.txt
R='/home/claude/folipe/'
OUT='#1a1022'
DEFS='<pattern id="dk" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#000"/><rect x="1" y="1" width="1" height="1" fill="#000"/></pattern><pattern id="dw" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#fff"/><rect x="1" y="1" width="1" height="1" fill="#fff"/></pattern>'
def guardar(ruta,w,h,cuerpo):
    open(R+ruta,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges"><defs>{DEFS}</defs>{cuerpo}</svg>')
def r(x,y,w,h,c,o=None,s=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"'+(f' opacity="{o}"' if o else '')+s+'/>'
def ro(x,y,w,h,c): return r(x,y,w,h,c,None,f' stroke="{OUT}" stroke-width="2"')
def dk(x,y,w,h,o=.35): return r(x,y,w,h,'url(#dk)',o)
def dw(x,y,w,h,o=.35): return r(x,y,w,h,'url(#dw)',o)
def poly(pts,c,o=None): return f'<polygon points="{pts}" fill="{c}"'+(f' opacity="{o}"' if o else '')+'/>'

# ---------------- PERSONAJES ----------------
P=[ # id, piel, pelo, ropa, pantalón, descripción fija
 ('folipe','#f2b990','#c0501f','#f4f1e6','#3a5a8c','FOLIPE: hombre de 29 años, flaco y desgarbado, pelo pelirrojo alborotado, nariz grande, gorro blanco de galletero torcido, delantal blanco manchado de chocolate, vaqueros azules, libro de texto asomando del bolsillo'),
 ('puri','#e9a987','#8a2be2','#d94f70','#44304f','PURI: mujer de 52 años, bajita y robusta, moño morado, gafas de pasta, bata rosa oscura de fábrica, brazos en jarras, mirada de no pasar ni una'),
 ('esceptica','#d99a73','#1d1d1d','#2f8f83','#2b2b3a','LA ESCÉPTICA (Maricarmen): mujer de 41 años, melena negra lisa, ceja levantada, uniforme verde azulado, brazos cruzados'),
 ('cobarde','#f6d0b5','#d8c26a','#8aa0b8','#566070','EL COBARDE (Anselmo): hombre de 35 años, pálido, pelo rubio escaso, sudoroso, uniforme gris azulado, hombros encogidos'),
 ('bocadillos','#e2a27c','#4b2e1e','#e08a1e','#5b3a29','BOCADILLOS (Paco): hombre de 47 años, grande y redondo, bigote natural castaño, peto naranja con migas, expresión soñadora'),
 ('don_evaristo','#efb3a0','#bdbdbd','#5b2a86','#2d1745','DON EVARISTO: hombre de 66 años, barrigón, calva con cortinilla gris, traje morado, chaleco dorado, puro de chocolate, sonrisa de tiburón'),
 ('borjamari','#f5c4a1','#e3b23c','#79c2e8','#d9c9a0','BORJAMARI: hombre de 24 años, bronceado, pelo rubio engominado hacia atrás, polo celeste con jersey al hombro, chinos beige, mocasines sin calcetines, palo de golf'),
 ('infiltrado_bigote','#e8ab86','#111111','#9aa35b','#4a4f2a','INFILTRADO DEL BIGOTE: hombre de edad indefinida, bigote postizo negro enorme y claramente mal pegado, uniforme verde oliva recién desembalado con la etiqueta colgando'),
 ('jueza','#d8946c','#5a5a5a','#151515','#151515','LA JUEZA: mujer de 58 años, pelo gris corto, gafas en la punta de la nariz, toga negra con puñetas blancas, mazo en la mano'),
 ('abogado_empresa','#f0bd9d','#2a1a10','#1f3a5f','#14263f','ABOGADO DE LA EMPRESA: hombre de 44 años, alto y afilado, pelo negro repeinado, traje azul marino de raya diplomática, corbata roja con galletitas'),
 ('trabajador_generico_1','#f2b990','#6b3e26','#4f7cac','#2f3e55','TRABAJADOR 1: hombre de 30 años, pelo castaño corto, mono azul de fábrica, redecilla en el pelo'),
 ('trabajador_generico_2','#c98a63','#1a1a1a','#c94f4f','#3d2b2b','TRABAJADORA 2: mujer de 26 años, coleta negra, mono rojo de fábrica, guantes de horno'),
 ('trabajador_generico_3','#8d5a3b','#0d0d0d','#5aa35a','#2d4a2d','TRABAJADOR 3: hombre de 39 años, piel oscura, pelo rapado, mono verde, cascos antirruido'),
 ('trabajador_generico_4','#f6d0b5','#e07b39','#b58ad6','#4a3a5c','TRABAJADORA 4: mujer de 55 años, pelo corto naranja, bata lila, carpeta de administración'),
 ('trabajador_generico_5','#e2a27c','#dedede','#d9b84a','#5c5125','TRABAJADOR 5: hombre de 63 años, pelo blanco, mono mostaza, lápiz en la oreja'),
 ('trabajador_generico_6','#f0c3a0','#3a7bd5','#e78fb0','#553344','TRABAJADORA 6: persona de 18 años, pelo teñido de azul, camiseta rosa de fábrica, auriculares al cuello'),
]
LARGO={'esceptica','trabajador_generico_2','trabajador_generico_4','jueza','puri'}
def sprite(n,piel,pelo,ropa,pant):
    ancho = 44 if n in('bocadillos','don_evaristo') else 36
    tx=32-ancho//2
    b=r(10,101,44,5,'#000',.35)+r(15,99,34,4,'#000',.2)
    # piernas y zapatos
    b+=ro(20,72,11,24,pant)+ro(33,72,11,24,pant)+r(34,73,9,22,'#000',.2)
    b+=ro(17,94,15,8,'#2b2433')+ro(33,94,15,8,'#2b2433')+r(19,95,6,2,'#fff',.25)+r(35,95,6,2,'#fff',.25)
    # brazos
    b+=ro(tx-8,46,9,28,ropa)+ro(tx+ancho-1,46,9,28,ropa)+ro(tx-8,72,9,8,piel)+ro(tx+ancho-1,72,9,8,piel)
    # torso
    b+=ro(tx,44,ancho,32,ropa)+r(tx+ancho-10,45,9,30,'#000',.2)+r(tx+2,46,5,12,'#fff',.15)
    # cuello y cabeza
    b+=r(27,40,10,6,piel)+r(27,43,10,3,'#000',.2)
    b+=ro(16,10,32,31,piel)+r(41,11,6,29,'#000',.13)+ro(14,22,4,9,piel)+ro(46,22,4,9,piel)
    # pelo
    if n=='don_evaristo':
        b+=ro(14,14,4,14,pelo)+ro(46,14,4,14,pelo)+r(22,12,20,2,pelo)
    elif n=='folipe':
        b+=ro(14,8,5,14,pelo)+ro(45,8,5,14,pelo)+r(15,10,34,5,pelo)+r(18,9,3,6,'#e0602c')+r(40,8,4,7,'#e0602c')
    elif n=='borjamari':
        b+=ro(15,6,34,10,pelo)+r(20,7,14,2,'#fff',.35)
    elif n in('trabajador_generico_3',):
        b+=r(16,9,32,5,pelo)
    elif n in LARGO:
        b+=ro(14,6,36,12,pelo)+ro(12,12,6,30,pelo)+ro(46,12,6,30,pelo)+r(20,7,12,2,'#fff',.3)
    else:
        b+=ro(15,6,34,12,pelo)+ro(14,12,4,12,pelo)+ro(46,12,4,12,pelo)+r(20,7,12,2,'#fff',.3)
    # cara
    b+=r(22,23,8,8,'#fff')+r(34,23,8,8,'#fff')+r(25,25,4,6,'#111')+r(37,25,4,6,'#111')+r(26,25,1,1,'#fff')+r(38,25,1,1,'#fff')
    ceja='#2a1a10' if pelo in('#dedede','#bdbdbd') else pelo
    b+=r(21,20,10,2,ceja)+r(33,20,10,2,ceja)
    if n=='esceptica': b+=r(33,18,10,2,ceja)+r(33,20,10,0,ceja)
    b+=r(30,29,4,6,'#000',.18)+r(27,36,10,2,'#8a2f2f')+r(27,35,10,1,'#000',.15)
    # extras por personaje
    if n=='folipe':
        b+=ro(13,0,38,10,'#fff')+r(12,8,40,3,'#ddd')+r(16,2,6,2,'#bbb',.5)
        b+=ro(tx+4,46,ancho-8,30,'#fff')+r(tx+8,56,8,5,'#5b2f1b')+r(tx+18,66,10,4,'#5b2f1b')
        b+=r(tx-2,52,6,10,'#8a2f2f')+r(tx-1,53,4,2,'#f3ead3')   # libro en el bolsillo
        b+=r(26,29,12,3,'#000',.12)
    if n=='puri':
        b+=ro(24,0,16,10,'#8a2be2')+ro(20,22,12,10,'none')+ro(34,22,12,10,'none')
        b+=r(18,42,30,2,'#fff',.2)
    if n=='cobarde': b+=r(46,12,3,6,'#8fd3ff')+r(47,18,1,2,'#8fd3ff')+r(20,17,24,0,'#000')
    if n=='bocadillos': b+=r(23,32,18,4,pelo)+r(22,33,3,4,pelo)+r(39,33,3,4,pelo)+r(tx+6,60,5,3,'#f3d29a')+r(tx+24,66,4,3,'#f3d29a')
    if n=='don_evaristo':
        b+=r(tx+ancho//2-6,44,12,32,'#e0b12a')+r(tx+ancho//2-1,44,2,32,'#8a6a12')+r(tx+ancho//2-6,60,12,1,'#8a6a12')
        b+=ro(38,37,14,3,'#6b3a1f')+r(50,37,2,3,'#ff6a1f')+r(27,2,10,0,'#000')+r(24,26,16,0,'#000')
        b+=r(23,33,18,3,'#bdbdbd',None)
    if n=='borjamari':
        b+=ro(tx-4,44,ancho+8,7,'#d86fa8')+r(tx+ancho//2-3,50,6,6,'#d86fa8')
        b+=r(57,30,3,56,'#bbb')+r(51,82,12,5,'#bbb')+r(57,30,3,3,'#555')
        b+=ro(17,94,15,8,'#8b4a1f')+ro(33,94,15,8,'#8b4a1f')
    if n=='infiltrado_bigote':
        b+=ro(21,31,22,6,'#000')+r(40,36,2,5,'#000')+r(44,50,6,8,'#fff')+r(45,52,4,1,'#c00')
    if n=='jueza':
        b+=r(20,40,24,4,'#fff')+r(26,44,12,10,'#fff',.9)+ro(21,22,10,9,'none')+ro(33,22,10,9,'none')
        b+=ro(56,50,6,18,'#6b3a1f')+r(54,48,10,6,'#6b3a1f')
    if n=='abogado_empresa':
        b+=r(30,44,4,22,'#c0392b')+r(28,44,8,5,'#c0392b')+r(tx+2,46,1,28,'#fff',.25)+r(tx+10,46,1,28,'#fff',.25)+r(tx+22,46,1,28,'#fff',.25)
    if n=='trabajador_generico_1': b+=r(15,5,34,3,'#fff',.6)
    if n=='trabajador_generico_2': b+=ro(tx-8,72,9,8,'#ddd')+ro(tx+ancho-1,72,9,8,'#ddd')+ro(48,12,6,14,pelo)
    if n=='trabajador_generico_3': b+=ro(12,18,6,12,'#e0602c')+ro(46,18,6,12,'#e0602c')+r(18,14,28,2,'#555')
    if n=='trabajador_generico_4': b+=ro(tx+ancho+2,56,8,12,'#f3ead3')
    if n=='trabajador_generico_5': b+=r(46,20,6,2,'#f4c430')
    if n=='trabajador_generico_6': b+=ro(16,38,32,4,'#222')+ro(12,24,6,10,'#222')+ro(46,24,6,10,'#222')
    return b
for n,piel,pelo,ropa,pant,_ in P: guardar(f'assets/personajes/{n}.svg',64,108,sprite(n,piel,pelo,ropa,pant))

# ---------------- ESCENARIOS ----------------
def bandas(x,y,w,h,cols):
    s=''; k=h/len(cols)
    for i,c in enumerate(cols): s+=r(x,round(y+i*k),w,round(k)+1,c)
    return s
def suelo(y0,c1,c2):
    s=r(0,y0,320,180-y0,c1)
    y=y0; k=3.0; i=0
    while y<180:
        s+=r(0,int(y),320,1,'#000',.22)
        if i%2==0: s+=r(0,int(y),320,int(k),c2,.18)
        y+=k; k*=1.35; i+=1
    for xx in range(-8,15):
        x=xx*40; s+=f'<line x1="{x}" y1="180" x2="{160+(x-160)*0.1}" y2="{y0}" stroke="#000" stroke-opacity=".18"/>'
    return s+r(0,y0,320,5,'#000',.28)+dk(0,y0+5,320,6,.2)
def fluor(xs,y=8):
    s=''
    for x in xs:
        s+=r(x-22,y,44,4,'#f5f5d8')+r(x-22,y+4,44,1,'#000',.3)+poly(f'{x-22},{y+5} {x+22},{y+5} {x+55},{y+70} {x-55},{y+70}','#fff6c0',.07)
    return s
def comedor():
    b=r(0,0,320,116,'#dcc592')+r(0,0,320,12,'#b99f69')+r(0,12,320,2,'#8f7848')+dk(0,14,320,6,.2)
    b+=r(0,62,320,3,'#e9d9ad')+r(0,80,320,36,'#4c7d62')+r(0,80,320,3,'#7fb095')+r(0,113,320,3,'#2b4d3a')
    for x in range(0,320,16): b+=r(x,83,1,30,'#000',.12)
    b+=suelo(116,'#a98d5e','#c9ad7d')
    b+=fluor((50,160,270))
    for x in (22,244):
        b+=r(x-2,22,56,44,'#5b3d1d')+bandas(x,24,52,40,['#6fb6ee','#86c9f3','#9bdcff','#b4e5ff','#c9eeff'])
        b+=r(x+26,24,2,40,'#5b3d1d')+r(x,44,52,2,'#5b3d1d')+r(x+6,30,14,4,'#fff')+r(x+10,28,14,4,'#fff')+r(x+34,50,12,3,'#fff')
        b+=r(x-4,66,60,3,'#7b5a30')+r(x-4,69,60,2,'#000',.25)
        b+=poly(f'{x},66 {x+52},66 {x+96},140 {x+30},140','#fff6c0',.12)
    b+=ro(146,18,22,22,'#f3ead3')+r(156,22,2,9,'#222')+r(156,29,7,2,'#222')+r(150,20,14,1,'#c0392b')
    b+=ro(190,26,26,30,'#8a5a2b')+r(193,29,20,24,'#f3ead3')+r(198,36,10,10,'#c98a3a')+r(200,38,2,2,'#4a2408')+r(204,41,2,2,'#4a2408')
    b+=ro(6,42,34,74,'#7a4a24')+r(10,48,12,24,'#8f5b2c')+r(24,48,12,24,'#8f5b2c')+r(10,76,12,34,'#8f5b2c')+r(24,76,12,34,'#8f5b2c')+r(32,82,3,3,'#ffd34a')
    b+=ro(12,30,22,8,'#1f7a46')+r(14,32,18,4,'#6bff9f')
    # mesa larga con bandejas
    b+=r(80,106,172,7,'#b98350')+r(80,106,172,1,'#e0b07a')+r(80,113,172,8,'#7d5230')+dk(80,113,172,8,.25)
    for x in (86,160,240): b+=r(x,121,5,6,'#5a3a1f')
    for x in (96,126,214,236): b+=r(x,102,12,4,'#fff')+r(x+2,100,8,2,'#ddd')
    b+=r(150,100,6,6,'#c0392b')+r(232,101,8,5,'#2f6fa8')
    return b
def archivo():
    b=r(0,0,320,120,'#6f7d5f')+dk(0,0,320,20,.18)+r(0,0,320,6,'#3f4535')
    for i in range(6):
        x=6+i*52
        b+=ro(x,26,46,94,'#4a5340')+r(x+3,29,40,88,'#3b4333')
        for j in range(4):
            yy=32+j*22
            b+=r(x+3,yy+17,40,3,'#222d22')
            for k in range(4):
                c=['#c9b27a','#a98d5e','#d9c9a0','#8f7848'][(i+j+k)%4]
                b+=ro(x+6+k*9,yy+4,8,13,c)
    b+=suelo(120,'#4a4f3f','#6c7358')
    b+=r(158,0,2,40,'#222')+ro(154,40,10,8,'#ffe9a0')+poly('154,48 164,48 230,150 88,150','#ffe9a0',.12)+poly('156,48 162,48 190,120 128,120','#fff6c0',.1)
    b+=r(0,44,320,2,'#000',.15)
    return b
def sala_electoral():
    b=r(0,0,320,120,'#7fa7b5')+r(0,0,320,10,'#4d666e')+dk(0,10,320,6,.2)+r(0,70,320,3,'#a9cbd6')+r(0,96,320,24,'#6b8e9a')
    b+=suelo(120,'#4d666e','#7fa7b5')
    b+=fluor((60,160,260))
    for x in (8,218): b+=ro(x,76,94,14,'#3a4750')+''.join(r(x+4+i*10,78,6,10,'#6b7a84') for i in range(9))+''.join(ro(x+8+i*28,60,16,14,'#c98a3a') for i in range(3))
    for x in (12,208): b+=poly(f'{x},44 {x+100},44 {x+90},58 {x+10},58','#d9a33f')+r(x,44,100,2,'#8a6a12')
    b+=ro(114,38,92,80,'#2d3e45')+r(118,42,84,72,'#374b54')+ro(142,60,36,56,'#d9a33f')+r(146,64,28,48,'#b8851f')
    for x,c in ((20,'#c94f4f'),(260,'#2f8f83')): b+=ro(x,98,40,22,'#c9b27a')+r(x+2,100,36,3,'#fff',.4)
    return b
def juzgado():
    b=r(0,0,320,122,'#8c6a52')
    for x in range(0,320,20): b+=r(x,6,18,112,'#7a5a43')+r(x+1,6,2,112,'#a07d62')+r(x+18,6,2,112,'#000',.2)
    b+=r(0,0,320,8,'#3a2418')+dk(0,8,320,6,.25)
    b+=suelo(122,'#4a3426','#6b4a36')
    b+=r(136,116,48,64,'#7a2a2a')+r(136,116,3,64,'#c9a227')+r(181,116,3,64,'#c9a227')
    b+=ro(100,66,120,54,'#5b3a27')+r(100,66,120,4,'#8a5a3a')+r(104,74,112,44,'#4a2e1f')+dk(104,74,112,44,.2)
    b+=ro(138,36,44,28,'#c9a227')+r(144,42,32,16,'#8a6a12')+r(156,44,8,12,'#f3ead3')+r(150,48,20,2,'#f3ead3')
    for x,c in ((20,'#c0392b'),(276,'#2f6fa8')): b+=r(x+10,26,2,70,'#c9a227')+poly(f'{x+12},28 {x+40},34 {x+12},52',c)
    for x in (14,244): b+=ro(x,98,62,24,'#6b4030')+r(x+2,100,58,3,'#8f5b3f')
    return b
def despacho():
    b=r(0,0,320,122,'#5b2a4a')+r(0,0,320,8,'#2b1226')+r(0,84,320,38,'#3f1d34')+r(0,84,320,3,'#c9a227')+dk(0,8,320,8,.25)
    b+=suelo(122,'#3d1d10','#5b2f1b')
    b+=r(30,122,260,58,'#7a1f2a',.45)+r(30,122,260,3,'#c9a227',.7)
    # retrato a caballo sobre una galleta
    b+=ro(104,10,112,78,'#c9a227')+bandas(108,14,104,70,['#9fd6f5','#bfe6ff','#e0f4ff','#9acd6a','#6fae4a'])
    b+=ro(124,56,72,22,'#c98a3a')+r(134,62,6,6,'#4a2408')+r(152,66,6,5,'#4a2408')+r(170,60,6,6,'#4a2408')+r(184,68,5,5,'#4a2408')
    b+=ro(148,38,38,22,'#8b4a1f')+ro(178,28,14,16,'#8b4a1f')+r(186,32,2,2,'#111')+ro(150,58,6,12,'#6b3a1f')+ro(176,58,6,12,'#6b3a1f')
    b+=ro(150,22,16,22,'#5b2a86')+ro(152,12,12,12,'#efb3a0')+r(153,10,10,3,'#bdbdbd')+r(156,19,6,2,'#8a2f2f')
    for x in (14,264): b+=ro(x,24,42,96,'#4a2a14')+''.join(r(x+4,28+i*22,34,3,'#2b1608')+''.join(r(x+6+k*8,12+28+i*22-4+4,6,14,['#8a2f2f','#2f6fa8','#c9a227','#2f8f83'][(i+k)%4]) for k in range(4)) for i in range(4))
    b+=ro(80,96,160,14,'#6b3a1f')+r(80,96,160,2,'#a06a3f')+r(86,110,10,18,'#4a2810')+r(224,110,10,18,'#4a2810')+dk(80,100,160,10,.2)
    b+=ro(150,86,20,10,'#2b6f4a')+r(155,80,10,6,'#ffe9a0')+poly('152,86 168,86 190,122 130,122','#ffe9a0',.08)
    return b
def inicio():
    b=bandas(0,0,320,100,['#1d1740','#2b2160','#463183','#7a3f8f','#c4577d','#f08a5d','#ffc36b'])+dk(0,40,320,30,.18)
    for (x,y) in ((20,10),(80,24),(140,8),(200,18),(260,12),(300,30),(50,40),(230,44)): b+=r(x,y,1,1,'#fff')
    b+=r(0,100,320,80,'#2b2235')+r(0,150,320,30,'#3d3446')+r(0,150,320,2,'#555')
    for x in range(0,320,32): b+=r(x,152,16,2,'#d9c27a',.5)
    b+=ro(30,62,260,90,'#8a4b2a')
    for y in range(66,150,6): b+=r(32,y,256,1,'#000',.15)
    for x,h in ((58,50),(232,58)): b+=ro(x,62-h,24,h,'#5b2f1b')+r(x-2,62-h-4,28,5,'#3b1f10')
    for x in (66,240):
        b+=r(x,0,0,0,'#000')+''.join(poly(f'{x+8+i*3},{12-i*10} {x+20+i*3},{12-i*10} {x+16+i*3},{2-i*10} {x+8+i*3},{2-i*10}','#d8d0e0',.35-.1*i) for i in range(0,1))
    b+=ro(120,72,80,28,'#c98a3a')+r(130,80,8,8,'#4a2408')+r(150,84,8,8,'#4a2408')+r(176,78,8,8,'#4a2408')+r(160,76,6,6,'#4a2408')
    for x in (44,84,224,256): b+=ro(x,104,24,30,'#2b2250')+r(x+2,106,20,14,'#ffd36b')+r(x+11,106,2,28,'#5b3d1d')+r(x+2,120,20,2,'#5b3d1d')
    b+=ro(132,106,56,46,'#5b3d1d')+r(136,110,22,42,'#3b2410')+r(162,110,22,42,'#3b2410')+r(154,128,3,3,'#ffd34a')+r(163,128,3,3,'#ffd34a')
    for x in range(10,320,12): b+=r(x,138,2,22,'#111')
    b+=r(0,136,320,2,'#111')+r(0,160,320,2,'#111')
    return b
FONDOS={'inicio':(inicio,'fachada de una fábrica de galletas al atardecer, chimeneas echando humo con forma de galleta, verja de hierro, gran galleta gigante en el tejado'),
'comedor':(comedor,'comedor de una fábrica de galletas con luz de mediodía por las ventanas, mesa larga con bandejas, reloj, cartel de galleta, puerta de salida; paredes beige y zócalo verde'),
'archivo':(archivo,'archivo polvoriento de la fábrica, archivadores metálicos hasta el techo, cajas de expedientes, una bombilla colgando con cono de luz'),
'sala_electoral':(sala_electoral,'sala de envasado convertida en colegio electoral, cintas transportadoras paradas con cajas de galletas, dos mesas electorales con mantel, cabinas de cartón, guirnaldas'),
'juzgado':(juzgado,'sala de un Juzgado de lo Social español, paneles de madera oscura, estrado, escudo dorado, banderas, bancos laterales, alfombra roja central'),
'despacho':(despacho,'despacho hortera de un empresario galletero, gran retrato al óleo del jefe montando a caballo sobre una galleta gigante, librerías, escritorio de caoba, alfombra granate')}
for k,(f,_) in FONDOS.items(): guardar(f'assets/escenarios/{k}.svg',320,180,f())

# ---------------- OBJETOS ----------------
def galleta(x,y,s): return ro(x,y,s,s,'#c98a3a')+r(x+s*.2,y+s*.25,s*.18,s*.18,'#4a2408')+r(x+s*.6,y+s*.5,s*.18,s*.18,'#4a2408')+r(x+s*.3,y+s*.7,s*.15,s*.15,'#4a2408')
O={
 'manual':(ro(8,4,32,38,'#8a2f2f')+r(10,6,3,34,'#5a1c1c')+r(18,12,18,10,'#f3ead3')+r(20,15,14,2,'#8a2f2f')+r(20,19,10,2,'#8a2f2f')+r(18,28,18,3,'#f3ead3',.6)+r(36,26,3,16,'#2f8f83'),'libro de texto grueso y manoseado de FP, tapas granates con la etiqueta IPE I escrita a mano, subrayados de colores, un punto de libro verde asomando y una mancha de cocido'),
 'urna':(ro(6,12,36,28,'#bfe6ff')+r(16,8,16,4,'#333')+r(8,14,6,24,'#fff',.4),'urna electoral transparente de metacrilato con ranura superior'),
 'papeleta':(ro(10,4,28,36,'#fff')+''.join(r(15,11+i*7,18,3,'#555') for i in range(4)),'papeleta electoral blanca con una lista de nombres'),
 'censo':(ro(8,4,32,36,'#f3ead3')+r(18,2,12,5,'#555')+''.join(r(13,12+i*6,22,3,'#2f5f8f') for i in range(5)),'tablilla con sujetapapeles y un listado de trabajadores'),
 'acta':(ro(9,4,30,36,'#ffe08a')+r(15,12,18,3,'#555')+r(15,18,14,3,'#555')+ro(26,26,10,10,'#c0392b'),'acta oficial amarillenta con sello rojo'),
 'grabadora':(ro(12,6,24,34,'#555')+r(16,10,16,10,'#7dff9b')+ro(20,26,8,8,'#c0392b'),'grabadora de voz de bolsillo con piloto rojo encendido'),
 'inventario':(ro(6,4,36,36,'#9ad29a')+''.join(r(11,10+i*7,26,3,'#1d4d1d') for i in range(4)),'hoja de inventario de almacén con casillas marcadas en verde'),
 'galleta':(galleta(8,6,32),'galleta redonda con pepitas de chocolate, mordida por un lado'),
 'bocadillo':(ro(4,16,40,8,'#e3b23c')+ro(4,24,40,6,'#c0392b')+ro(4,30,40,9,'#e3b23c'),'bocadillo de chorizo envuelto a medias en papel de aluminio'),
 'calendario':(ro(6,6,36,34,'#fff')+r(6,6,36,9,'#c0392b')+r(26,25,10,10,'#ffcf4a'),'calendario de pared con dos fechas rodeadas en rojo, muy cercanas entre sí'),
 'expediente':(ro(5,10,38,30,'#d9a33f')+r(5,5,16,6,'#d9a33f')+r(14,22,20,5,'#fff'),'carpeta marrón de expediente completamente vacía, con telarañas'),
 'horoscopo':(ro(8,4,32,36,'#b58ad6')+r(18,14,12,12,'#ffcf4a'),'página de revista con el horóscopo, signo de Tauro subrayado'),
 'peluche':(ro(10,12,28,28,'#e78fb0')+ro(8,4,10,10,'#e78fb0')+ro(30,4,10,10,'#e78fb0')+r(17,21,4,4,'#111')+r(28,21,4,4,'#111'),'osito de peluche rosa con casco de obra'),
 'carta':(ro(6,10,36,28,'#f3ead3')+r(20,20,9,9,'#c0392b'),'carta de amor perfumada con sello de lacre'),
 'archivador':(ro(8,2,32,42,'#4a5340')+r(14,10,20,5,'#c9c9a0')+r(14,26,20,5,'#c9c9a0'),'archivador metálico verde con cajones entreabiertos'),
 'pizarra':(ro(2,6,44,34,'#6b5327')+r(5,9,38,28,'#1f4d38')+r(10,17,22,3,'#fff')+r(10,25,28,3,'#fff'),'pizarra verde con cuentas de tiza'),
 'lista':(ro(9,3,30,40,'#fff')+''.join(r(14,9+i*8,5,5,'#56d67a')+r(22,10+i*8,13,3,'#555') for i in range(4)),'formulario de candidatura con casillas y un bolígrafo atado con una cuerda'),
 'mocasines':(ro(4,24,18,12,'#8b4a1f')+ro(26,24,18,12,'#8b4a1f')+r(8,26,3,3,'#e0b07a')+r(30,26,3,3,'#e0b07a'),'par de mocasines de ante con borlas, impolutos'),
 'palo_golf':(r(30,2,4,36,'#999')+ro(12,34,22,8,'#999'),'palo de golf cromado con funda bordada con unas iniciales'),
 'firmas':(ro(6,6,36,36,'#ffe08a')+r(12,18,24,3,'#2f5f8f')+r(12,28,18,3,'#2f5f8f'),'hoja de firmas de avales con garabatos'),
}
for k,(b,_) in O.items(): guardar(f'assets/objetos/{k}.svg',48,48,b)
O2={ # objetos que no son cuadrados: id:(ancho,alto,cuerpo,descripción)
 'maquina':(40,64,ro(2,2,36,60,'#c0392b')+r(6,6,22,34,'#1b2a3a')+''.join(r(8,8+i*10,18,8,c) for i,c in enumerate(['#f3d29a','#e07b39','#6fae4a'])) + r(30,8,6,30,'#555')+''.join(r(31,10+i*6,4,3,'#7dff9b') for i in range(4))+ro(6,46,28,12,'#111')+r(8,48,24,2,'#666'),'máquina expendedora de aperitivos, roja, con cristal y filas de galletas y bolsas, bandeja de recogida oscura'),
 'tablon':(48,32,ro(2,2,44,28,'#8a5a2b')+r(4,4,40,24,'#d9b878')+r(8,7,14,10,'#fff')+r(26,8,12,8,'#f2e08a')+r(10,19,10,6,'#c0392b')+r(28,19,12,6,'#fff')+r(14,5,2,2,'#c0392b')+r(31,6,2,2,'#2f6fa8'),'tablón de corcho de anuncios con comunicados, notas y chinchetas de colores'),
 'reloj_fichar':(24,32,ro(2,2,20,28,'#777')+r(5,5,14,10,'#7dff9b')+r(7,7,10,6,'#133')+r(6,18,12,3,'#222')+r(8,24,8,3,'#222'),'reloj de fichar de pared con pantalla verde y ranura para tarjetas'),
}
for k,(w,h,b,_) in O2.items(): guardar(f'assets/objetos/{k}.svg',w,h,b)

# ---------------- FINALES ----------------
FI={
 'victoria_elecciones':('#2d6a3e',poly('160,30 200,180 120,180','#fff6c0',.12)+galleta(130,64,60)+''.join(r(20+i*28,20+(i*37)%90,5,5,['#ffcf4a','#ff6b9a','#7dd8ff'][i%3]) for i in range(11)),'recuento electoral triunfal en la fábrica, Folipe a hombros de sus compañeros, confeti de migas, urna abierta'),
 'fracaso_elecciones':('#6a2d2d',ro(120,70,80,60,'#bfe6ff')+r(110,95,100,8,'#c0392b')+dk(0,0,320,180,.2),'urna precintada con cinta roja de impugnación, Folipe sentado abatido, Don Evaristo riéndose al fondo'),
 'final_historico':('#8a6a12',poly('160,10 220,180 100,180','#fff6c0',.14)+galleta(110,45,100),'Folipe y Don Evaristo firmando un convenio sobre una galleta gigante, plantilla celebrando, hornos nuevos brillando'),
 'final_agridulce':('#5a4a6a',galleta(130,65,60)+r(175,55,30,80,'#5a4a6a'),'Folipe mirando media galleta con un acuerdo a medio firmar, compañeros con gesto de bueno podría ser peor'),
 'final_faro':('#1d3557',bandas(0,0,320,100,['#1d3557','#27496f','#3a6a94'])+ro(145,40,30,110,'#f3ead3')+r(145,70,30,20,'#c0392b')+ro(175,42,110,14,'#ffcf4a')+poly('175,42 320,10 320,70','#ffe9a0',.2)+r(0,150,320,30,'#2a6f97')+dk(0,150,320,30,.2),'Folipe solo en un faro azotado por las olas, con un puesto de galletas y una gaviota como única clienta'),
}
for k,(c,ex,_) in FI.items(): guardar(f'assets/finales/{k}.svg',320,180,r(0,0,320,180,c)+ex)

# ---------------- PROMPTS ----------------
ENC=("ESTILO COMÚN: ilustración pixel art de aventura gráfica de los años 90 (espíritu de LucasArts, SCUMM, Day of the Tentacle y Monkey Island 2), "
"pixelado limpio, paleta rica de 64 colores, sombreado con dithering suave, perspectivas algo exageradas y humor visual absurdo, sin texto ni letras en la imagen, sin marcas de agua.")
out=["PROMPTS PARA GENERAR LOS GRÁFICOS DEFINITIVOS","Cómo sustituir: genera la imagen, guárdala en la carpeta indicada y escribe su ruta en la columna archivo_imagen del Excel (hojas personajes, objetos, fondos o finales). No hace falta tocar código.",""]
def add(ruta,tam,fondo_,desc): out.extend([f"==== {ruta}",ENC,f"TAMAÑO: {tam}",f"FONDO: {fondo_}",f"DESCRIPCIÓN: {desc}",""])
for p in P: add(f'assets/personajes/{p[0]}.png','640x1080 px (proporción 64:108)','transparente (PNG con canal alfa)',f'Personaje de cuerpo entero, de frente, pies en el borde inferior. Descripción fija, no la cambies entre imágenes: {p[5]}.')
for k,(f,d) in FONDOS.items(): add(f'assets/escenarios/{k}.png','1920x1080 px (16:9)','opaco',f'Escenario sin personajes, con suelo despejado en el tercio inferior para colocar sprites: {d}.')
for k,(b,d) in O.items(): add(f'assets/objetos/{k}.png','512x512 px','transparente (PNG con canal alfa)',f'Objeto de inventario, centrado, una sola pieza: {d}.')
for k,(w,h,b,d) in O2.items(): add(f'assets/objetos/{k}.png',f'{w*16}x{h*16} px (proporción {w}:{h})','transparente (PNG con canal alfa)',f'Objeto del escenario, una sola pieza: {d}.')
fix={p[0]:p[5] for p in P}
for k,(c,ex,d) in FI.items(): add(f'assets/finales/{k}.png','1920x1080 px (16:9)','opaco',f'Ilustración de final: {d}. Personajes, con su descripción fija: '+fix['folipe']+'.'+(' '+fix['don_evaristo']+'.' if 'Evaristo' in d else ''))
open(R+'prompts_imagenes.txt','w').write('\n'.join(out))
print('ok')
