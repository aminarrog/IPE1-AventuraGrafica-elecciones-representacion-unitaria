# Fuente del Excel: genera datos/contenidos.xlsx
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
H={}
def hoja(nombre,cols,filas=()):
    H[nombre]=(cols,[list(f)+['']*(len(cols)-len(f)) for f in filas])
def mas(nombre,filas):
    cols,old=H[nombre]; old.extend([list(f)+['']*(len(cols)-len(f)) for f in filas])

hoja('config',['clave','valor','nota_profesor'],[
 ['titulo','FOLIPE y el secreto del comité de empresa'],
 ['escena_inicial','c1a','id de la primera escena'],
 ['segundos_capitulo_1',150],['segundos_capitulo_2',120],['segundos_capitulo_3',180],['segundos_capitulo_4',150],['segundos_capitulo_5',150],
 ['puntos_acierto',100],['puntos_combo',20,'extra por cada acierto seguido'],['combo_maximo',5,'tope de aciertos que suman combo'],
 ['puntos_por_segundo_sobrante',2],['penalizacion_fallo',50],['penalizacion_pista',75],
 ['vidas',0,'0 = sin vidas (nadie se queda fuera). El riesgo de nulidad hace de vidas en el capítulo 3'],
 ['segundos_parpadeo_pista',30],
 ['porcentaje_3_estrellas',90,'% de aciertos del capítulo para 3 estrellas'],['porcentaje_2_estrellas',65],
 ['capitulo_riesgo',3],['riesgo_por_error',20,'cuánto sube el medidor con cada error grave'],['riesgo_limite',60,'si el riesgo acaba EN este valor o por encima, las elecciones se impugnan'],
 ['conviccion_inicial',40],['conviccion_por_acierto',15],['conviccion_por_fallo',15],['conviccion_nulidad',85,'convicción mínima para sentencia de nulidad'],
 ['negociacion_inicial',50],
 ['url_apps_script','','pega aquí la URL /exec de tu Apps Script (opcional)'],
 ['velocidad_andar',70,'velocidad de Folipe (px por segundo en pantalla de 320x180)'],
 ['suelo_x_min',10],['suelo_x_max',310],['suelo_y_min',122,'zona por la que se puede andar; cada escena puede cambiarla en la columna suelo'],['suelo_y_max',176],
 ['ms_por_letra',22,'velocidad de escritura de los diálogos'],['ms_lectura_base',500,'pausa tras escribir un diálogo, antes de cerrarse solo'],['ms_lectura_letra',12,'pausa extra por letra'],
])

hoja('musica',['id','bpm','onda','melodia','bajo','percusion','nota_profesor'],[
['menu',104,'square','C4 . E4 G4 . E4 C5 . | B4 . G4 . D5 . . . | A4 . C5 E5 . C5 A4 . | G4 . B4 D5 . . . .','C2 . C2 . G2 . G2 . | G2 . G2 . D2 . D2 . | A2 . A2 . E2 . E2 . | G2 . G2 . G2 . D2 .','k.hhs.h.','notas: C4 = do central, # sostenido, b bemol, . silencio, - alarga la nota'],
['c1',116,'square','E4 . G4 A4 . C5 B4 A4 | G4 . E4 . D4 E4 G4 . | A4 . C5 D5 . E5 D5 C5 | B4 A4 G4 E4 A4 . . . | E4 . G4 A4 . C5 B4 A4 | G4 . E4 . F4 E4 D4 . | C4 E4 A4 C5 E5 . D5 C5 | B4 G4 E4 G4 A4 . . .','A2 . A2 . E2 . E2 . | G2 . G2 . D2 . D2 . | F2 . F2 . C3 . C3 . | E2 . E2 . A2 . A2 . | A2 . A2 . E2 . E2 . | G2 . G2 . D2 . D2 . | F2 . F2 . C3 . C3 . | E2 . E2 . E2 . A2 .','k.h.s.h.','comedor: alegre y algo nervioso'],
['c2',92,'square','D4 . F4 . A4 . G4 F4 | E4 . . . D4 . . . | D4 . F4 . A4 . C5 A4 | G4 . . . F4 . E4 . | D4 . A4 . D5 . C5 A4 | Bb4 . . . A4 . G4 . | F4 . A4 . C5 . Bb4 A4 | G4 . E4 . D4 . . .','D2 . . . A2 . . . | C2 . . . G2 . . . | D2 . . . A2 . . . | C2 . . . G2 . . . | D2 . . . A2 . . . | Bb1 . . . F2 . . . | F2 . . . C3 . . . | G2 . . . D2 . . .','k...s...','archivo: misterioso y lento'],
['c3',124,'square','C4 C4 E4 G4 C5 . G4 . | F4 F4 A4 C5 F5 . C5 . | G4 G4 B4 D5 G5 . D5 . | C5 . E5 . G5 . . . | A4 A4 C5 E5 A5 . E5 . | F4 F4 A4 C5 F5 . C5 . | G4 . B4 . D5 . G4 . | C5 . . . . . . .','C2 . G2 . C2 . G2 . | F2 . C3 . F2 . C3 . | G2 . D3 . G2 . D3 . | C2 . G2 . C2 . G2 . | A2 . E3 . A2 . E3 . | F2 . C3 . F2 . C3 . | G2 . D3 . G2 . D3 . | C2 . G2 . C2 . . .','k.hhs.hh','sala electoral: marcha animada'],
['c4',100,'square','E4 . G4 . B4 . G4 . | F#4 . A4 . C5 . A4 . | E4 . G4 . B4 . E5 . | D#5 . . . B4 . . . | C5 . B4 . A4 . G4 . | F#4 . G4 . A4 . F#4 . | E4 . . . G4 . B4 . | E5 . . . . . . .','E2 . . . E2 . B2 . | A2 . . . A2 . E3 . | E2 . . . E2 . B2 . | B2 . . . F#2 . . . | A2 . . . A2 . E3 . | D2 . . . D2 . A2 . | E2 . . . E2 . B2 . | E2 . B2 . E2 . . .','k..hs..h','juzgado: solemne y tenso'],
['c5',134,'square','E4 G4 B4 E5 . D5 B4 . | C5 . A4 . B4 . G4 . | E4 G4 B4 E5 . F#5 G5 . | F#5 . D5 . B4 . . . | G4 B4 D5 G5 . F#5 D5 . | E5 . C5 . A4 . . . | B4 . D5 . F#5 . E5 D5 | E5 . . . . . . .','E2 . B2 . E2 . B2 . | A2 . E3 . A2 . E3 . | E2 . B2 . E2 . B2 . | D2 . A2 . D2 . A2 . | G2 . D3 . G2 . D3 . | C2 . G2 . A2 . E3 . | B1 . F#2 . B1 . F#2 . | E2 . B2 . E2 . . .','k.hsk.hs','despacho: duelo de insultos'],
])
I=[ # interfaz
('btn_pista','Pista'),('btn_manual','Libro de IPE'),('btn_pausa','Pausa'),('btn_sonido_on','Sonido: sí'),('btn_sonido_off','Sonido: no'),
('btn_cerrar','Cerrar'),('btn_continuar','Continuar'),('btn_seguir','Seguir jugando'),('btn_salir','Salir al inicio'),('btn_jugar','Jugar'),
('btn_ajustes','Ajustes'),('btn_guardar','Guardar'),('btn_cancelar','Cancelar'),('btn_comprobar','Comprobar'),('btn_responder','Responder'),
('btn_descargar','Descargar informe'),('btn_imprimir','Imprimir'),('btn_siguiente_capitulo','Siguiente capítulo'),('btn_ver_creditos','Ver créditos'),
('btn_enviar_ranking','Enviar al ranking'),('btn_inicio','Volver al inicio'),
('girar_movil','Gira el móvil. Esta aventura sindical se vive en horizontal.'),
('inicio_subtitulo','Una aventura gráfica sobre la representación unitaria. 312 trabajadores, un jefe y demasiadas galletas.'),
('hud_capitulo','Cap. {n}'),('hud_puntos','{n} pts'),('hud_combo','Combo x{n}'),('hud_riesgo','Riesgo de nulidad'),
('tiempo_agotado','Se acabó el tiempo. Pierdes el bonus de tiempo, pero puedes terminar el capítulo con calma.'),
('aviso_titulo','Un momento'),
('pausa_titulo','Pausa'),('pausa_texto','El contador está parado. Aprovecha para hacer valer tu derecho al descanso (art. 34.4 ET).'),
('pista_titulo','La voz de la profe de IPE te susurra una pista (-{p} puntos)'),
('fb_bien','¡Correcto! +{p} puntos'),('fb_mal','Fallo. -{p} puntos'),('fb_correcta','La respuesta correcta:'),
('ref_articulo','Art. {a}'),('ref_pagina','Manual, pág. {p}'),
('manual_titulo','Mi libro de IPE I'),('manual_buscar','Buscar en el libro...'),('manual_sin_resultados','Mi profe de IPE no explicó eso. Prueba con otra palabra.'),('manual_pagina','Pág. {p}.'),
('verbo_mirar','Mirar'),('verbo_hablar','Hablar'),('verbo_coger','Coger'),('verbo_usar','Usar'),('verbo_dar','Dar'),
('frase_con_objeto','{verbo} {objeto} con'),
('dialogo_continuar','(toca para seguir)'),
('defecto_mirar','No veo nada que el Estatuto no haya visto ya. | Fascinante. Y completamente irrelevante. | Lo miro. Me mira. Nos respetamos.'),
('defecto_hablar','Le hablo. Ejerce su derecho a no contestar. | No tiene representación legal ni conversación. | Mejor no. Luego se encariña.'),
('defecto_coger','No puedo coger eso. Sería apropiación indebida y ya tengo bastante. | Pesa más que mi conciencia de clase. | No cabe en el delantal.'),
('defecto_usar','Eso no funciona. Como el aire acondicionado desde 2009. | El Estatuto no contempla esa maniobra. | Podría, pero Prevención de Riesgos me está mirando.'),
('defecto_dar','No lo quiere. | Eso sería salario en especie y tributa. | Me guardo mis regalos para la cesta de Navidad.'),
('mini_clasificar_titulo','Revisión del censo'),
('censo_instrucciones','Arrastra cada ficha a su casilla (o tócala y luego toca la casilla). Pulsa «Mirar» en cada ficha: hay recién llegados con bigote que no son lo que parecen.'),
('censo_mazo','Fichas sin clasificar'),('censo_ambos','Puede votar y ser candidato'),('censo_vota','Solo puede votar'),('censo_ninguno','Ni vota ni es candidato'),
('censo_ficha','{edad} años · {meses} meses · {colegio}'),
('censo_pregunta','Censo: {nombre} ({edad} años, {meses} meses de antigüedad)'),
('censo_faltan','Todavía quedan fichas sin clasificar. La democracia no admite montoncitos.'),
('censo_perfecto','Censo impecable. La profe de IPE llora de emoción.'),('censo_con_fallos','Fichas mal clasificadas: {n}'),
('mini_retos_titulo','Reto'),
('btn_tirar_bigote','Tirar del bigote'),('censo_bigote_titulo','Bajo el bigote...'),
('censo_ley_nietos','¡Es un familiar del jefe! Esto es peor que la ley de nietos...'),
('ayuda_movimiento','Toca el suelo para andar. Elige un verbo y toca a alguien o algo. También puedes usar las flechas del teclado.'),
('estrella_llena','★'),('estrella_vacia','☆'),
('capitulo_1','Unidos o hechos migas'),('capitulo_2','La cuenta de la vieja'),('capitulo_3','La mesa de la verdad'),('capitulo_4','Objeción, señoría'),('capitulo_5','El insulto final'),
('informe_titulo','Informe del capítulo {n}:'),('informe_tiempo','Tiempo'),('informe_puntos','Puntos'),('informe_bonus','Bonus de tiempo'),('informe_aciertos','Aciertos'),('informe_fallos','Fallos'),('informe_pistas','Pistas usadas'),
('informe_lista_fallos','Qué repasar'),('informe_sin_fallos','Ni un fallo. Sospechoso.'),
('informe_respondiste','Respondiste:'),('informe_era','Respuesta correcta:'),('informe_porque','Por qué:'),
('informe_archivo','informe-folipe'),('informe_global','Informe global'),('informe_col_capitulo','Capítulo'),('informe_col_estrellas','Estrellas'),
('creditos_titulo','FIN'),('creditos_texto','Ningún trabajador fue trasladado durante la realización de este videojuego. Dos galletas sí.'),
('ranking_titulo','Top 10'),('ranking_cargando','Consultando el ranking...'),('ranking_vacio','Todavía no hay nadie. La gloria está vacante.'),
('ranking_online','Ranking de clase (en línea).'),('ranking_sin_enlace','Sin enlace de ranking: se muestran solo las partidas de este dispositivo.'),('ranking_sin_conexion','No se ha podido conectar con el ranking: se muestran solo las partidas de este dispositivo.'),
('ranking_puesto','#'),('ranking_alias','Alias'),('ranking_grupo','Grupo'),
('ranking_envio_titulo','Entra en el ranking'),('ranking_privacidad','Escribe solo un alias. Nunca tu nombre y apellidos.'),
('ranking_falta_alias','Escribe un alias primero.'),('ranking_enviando','Enviando...'),('ranking_enviado','¡Enviado al ranking de clase!'),
('ranking_guardado_local','No hay enlace de ranking: tu partida se ha guardado solo en este dispositivo.'),('ranking_error_envio','No se ha podido enviar: tu partida se ha guardado solo en este dispositivo.'),
('ajustes_titulo','Ajustes'),('ajustes_enlace','Pegar enlace del ranking'),('ajustes_ayuda','Es la URL del Apps Script, la que acaba en /exec. Las instrucciones están en LEEME.txt. Déjalo vacío para usar el de config o el ranking local.'),
]
hoja('interfaz',['id','texto'],I)

pers=[('folipe','Folipe','Galletero torpe pero obstinado. Se leyó el Estatuto por error.','#7dff9b'),
('puri','Puri','Veterana de hornos. Teme a pocas cosas y ninguna es humana.','#ff8ad8'),
('esceptica','Maricarmen','La escéptica. No se cree ni su nómina.','#7dd8ff'),
('cobarde','Anselmo','El cobarde. Pide perdón a las puertas automáticas.','#fff07a'),
('bocadillos','Paco','Solo piensa en el bocadillo. A veces, en el segundo bocadillo.','#ffa94d'),
('don_evaristo','Don Evaristo','El jefe. Se ha hecho retratar a caballo sobre una galleta.','#c99bff'),
('borjamari','Borjamari','Sobrino del jefe. Mozo de almacén de toda la vida (desde el martes).','#9be8ff'),
('infiltrado_bigote','Señor del bigote','Lleva dos semanas en la empresa y diez minutos con ese bigote.','#cfd68a'),
('jueza','Su señoría','Ha visto de todo. Esto, no.','#ffffff'),
('abogado_empresa','Abogado de la empresa','Factura por adverbio.','#8fb0ff'),
]+[(f'trabajador_generico_{i}',f'Compañero/a {i}','Plantilla de Galletas Martínez.','#dddddd') for i in range(1,7)]
VOZ={'folipe':230,'puri':300,'esceptica':330,'cobarde':370,'bocadillos':140,'don_evaristo':105,'borjamari':190,'infiltrado_bigote':150,'jueza':280,'abogado_empresa':170,'profe_ipe':420}
pers.append(('profe_ipe','Voz de la profe de IPE','Solo la oye Folipe. No es sana.','#ffd37a'))
hoja('personajes',['id','nombre','descripción','archivo_imagen','color','voz','estilo'],[[a,b,c,(f'assets/personajes/{a}.svg' if a!='profe_ipe' else ''),d,VOZ.get(a,200),'voz' if a=='profe_ipe' else ''] for a,b,c,d in pers])

obj=[('manual','libro de IPE I'),('maquina','máquina expendedora'),('tablon','tablón de anuncios'),('reloj_fichar','reloj de fichar'),('urna','urna'),('papeleta','papeleta'),('censo','censo'),('acta','acta'),('grabadora','grabadora'),('inventario','inventario'),('galleta','galleta sospechosa'),
('bocadillo','bocadillo de chorizo'),('calendario','calendario'),('expediente','carpeta de expediente'),('horoscopo','horóscopo'),('peluche','oso de peluche'),('carta','carta perfumada'),
('archivador','archivador'),('pizarra','pizarra'),('lista','mesa de candidaturas'),('mocasines','mocasines'),('palo_golf','palo de golf'),('firmas','hoja de avales')]
hoja('objetos',['id','nombre','archivo_imagen'],[[a,b,f'assets/objetos/{a}.svg'] for a,b in obj])
hoja('fondos',['id','archivo_imagen'],[[a,f'assets/escenarios/{a}.svg'] for a in ['inicio','comedor','archivo','sala_electoral','juzgado','despacho']])

hoja('finales',['id','puntos_minimos','archivo_imagen','título','texto','nota_profesor'],[
['victoria_elecciones','','assets/finales/victoria_elecciones.svg','¡Victoria en el recuento!','Trece representantes, siete de la lista de Folipe. El comité de empresa existe. Don Evaristo ha pedido que le traigan sales.','imagen del final del capítulo 3'],
['fracaso_elecciones','','assets/finales/fracaso_elecciones.svg','Elecciones impugnadas','Demasiadas irregularidades en la mesa, la votación o el escrutinio. Se han impugnado por el procedimiento arbitral del art. 76 ET, que cabe, entre otros motivos, por vicios graves que puedan afectar a las garantías del proceso y alteren el resultado.','imagen del final del capítulo 3'],
['final_historico',11000,'assets/finales/final_historico.svg','Acuerdo histórico','No hay traslado, hay hornos nuevos, plus de turnos y conciliación. Don Evaristo ha encargado otro retrato: esta vez va andando.','puntos mínimos para este final (calibrado: partida perfecta ≈ 14.000-17.000, todo mal ≈ 2.000)'],
['final_agridulce',5500,'assets/finales/final_agridulce.svg','Acuerdo agridulce','El traslado se frena y se consigue alguna mejora, pero quedó mucho sobre la mesa. Sobre todo migas.','puntos mínimos para este final'],
['final_faro',0,'assets/finales/final_faro.svg','El faro','Folipe vende galletas en un faro a 600 km. Tiene una sola clienta, es una gaviota y ya ha pedido elecciones a delegada de personal.','se obtiene por debajo del mínimo anterior'],
])

hoja('escenas',['id','capítulo','tipo','fondo','personajes en pantalla','objetos','datos','meta','intro','al_terminar','siguiente','objetivo','pista','nota_profesor','suelo','musica'])
hoja('interacciones',['escena','objetivo','verbo','condición','dialogo'])
hoja('dialogos',['id','escena','personaje','texto','opciones','destino','puntos','condición','efecto','explicación','artículo','página','nota_profesor'])
hoja('censo',['nombre','edad','antigüedad en meses','colegio','interesado','contratado_por_el_jefe','respuesta_correcta','detalle','explicación','artículo','página','nota_profesor','bigote_quitado','revela'])
hoja('retos',['id','capítulo','tipo','personaje','enunciado','opciones','correcta','explicación','artículo','página','nota_profesor'])
hoja('manual',['sección','página','título','contenido','nota_profesor'])

def esc(*f,suelo='',musica=''): mas('escenas',[list(f)+['']*(14-len(f))+[suelo,musica]])
def inter(e,filas): mas('interacciones',[[e,*f] for f in filas])
def D(id,e,p,texto,ops='',dest='',pts='',cond='',ef='',exp='',art='',pag='',nota=''):
    mas('dialogos',[[id,e,p,texto,ops,dest,pts,cond,ef,exp,art,pag,nota]])
def reto(*f): mas('retos',[f])

# ================= MANUAL =================
mas('manual',[
['Órganos',1,'Qué es la representación unitaria','Apuntes de IPE I, con la letra de mi profe: la representación UNITARIA la eligen TODOS los trabajadores de la empresa o centro, estén afiliados a un sindicato o no, y representa a todos.\nTiene dos formas: delegados de personal (plantillas pequeñas) y comité de empresa (desde 50 trabajadores).\nLos dos tienen, en esencia, las mismas competencias y garantías. Artículos 61, 62 y 63 del ET.'],
['Órganos',2,'Tabla: trabajadores y número de delegados de personal','Trabajadores | Delegados de personal\nMenos de 6 | Ninguno\nDe 6 a 10 | 1, solo si lo deciden los trabajadores por mayoría (voluntario)\nDe 11 a 30 | 1\nDe 31 a 49 | 3\nDesde 50 | Ya no hay delegados: corresponde comité de empresa\nArtículo 62.1 del ET.'],
['Órganos',3,'Tabla: trabajadores y miembros del comité de empresa','Trabajadores | Miembros del comité\nDe 50 a 100 | 5\nDe 101 a 250 | 9\nDe 251 a 500 | 13\nDe 501 a 750 | 17\nDe 751 a 1.000 | 21\nMás de 1.000 | 2 más por cada 1.000 o fracción, con un máximo de 75\nArtículo 66.1 del ET.'],
['Órganos',4,'Unitaria frente a sindical','No los confundas, que te conozco.\nPregunta | Representación unitaria | Representación sindical\nQuién la elige | Toda la plantilla | Los afiliados a cada sindicato\nA quién representa | A todos los trabajadores | Sobre todo a los afiliados a ese sindicato\nÓrganos | Delegados de personal y comité de empresa | Secciones sindicales y delegados sindicales\nHacen falta elecciones | Sí | No para crear una sección sindical\nNorma principal | ET, arts. 61 a 76 | LO 11/1985, de Libertad Sindical, arts. 8 a 11\nDelegados sindicales con garantías | No aplica | En empresas o centros de más de 250 trabajadores, por sindicatos con presencia en el comité (art. 10 LOLS)'],
['Elecciones',5,'Quién promueve las elecciones','Pueden promoverlas los sindicatos más representativos, los que tengan un mínimo del 10 % de representantes en la empresa o los propios trabajadores del centro por acuerdo mayoritario.\nSe comunica a la empresa y a la oficina pública con al menos un mes de antelación al inicio del proceso (preaviso). Artículo 67.1 y 67.2 del ET.\nEl mandato dura cuatro años. Artículo 67.3.','El juego comprime los plazos: en la realidad el proceso dura semanas.'],
['Elecciones',6,'Requisitos para votar y para ser elegido','Derecho | Edad | Antigüedad en la empresa\nVotar (elector) | 16 años cumplidos | 1 mes\nSer candidato (elegible) | 18 años cumplidos | 6 meses\nEl convenio colectivo puede rebajar la antigüedad para ser elegible hasta 3 meses en actividades con movilidad de personal. Esa rebaja NO afecta a la edad.\nHay que cumplir LAS DOS cosas: edad y antigüedad. Artículo 69.2 del ET.'],
['Elecciones',7,'Colegios electorales','En el comité de empresa el censo se divide en dos colegios: uno de técnicos y administrativos y otro de especialistas y no cualificados (operarios). El convenio puede crear un tercero.\nLos puestos del comité se reparten entre los colegios en proporción a los trabajadores de cada uno.\nEjemplo de clase: puestos del colegio = puestos totales x trabajadores del colegio / plantilla total. Artículo 71.1 del ET.'],
['Elecciones',8,'Listas','Al comité se vota con listas cerradas y bloqueadas: se elige una lista entera, sin tachar ni añadir nombres, y salen elegidos por el orden en que figuran.\nCada lista debe tener, COMO MÍNIMO, tantos nombres como puestos a cubrir en su colegio. Puede tener más.\nSi alguien renuncia antes de la votación, la lista sigue valiendo mientras conserve al menos el 60 % de los puestos a cubrir. Artículo 71.2 del ET.\nLos delegados de personal, en cambio, se votan en lista abierta, por personas. Artículo 70.'],
['Elecciones',9,'Quién presenta candidatos y avales','Pueden presentar candidaturas los sindicatos legalmente constituidos, las coaliciones de sindicatos y los trabajadores que avalen su candidatura con firmas.\nFirmas necesarias para una candidatura independiente: al menos el TRIPLE de los puestos a cubrir, de electores de su mismo centro y colegio.\nSer familiar del jefe no quita por sí solo el derecho a presentarse, si se cumplen los requisitos. Lo que nadie puede exigirte es que lo metas en TU lista. Artículo 69.2 y 69.3 del ET.','Personal de alta dirección y quienes ejercen como empresario quedan fuera. El juego asume que Borjamari es un trabajador ordinario.'],
['Votación',10,'La mesa electoral: composición','Elecciones a comité: una mesa por cada colegio y por cada 250 electores o fracción.\nPuesto | Quién\nPresidente/a | El trabajador de mayor antigüedad\nVocal | El elector de mayor edad\nVocal y secretario/a | El elector de menor edad\nNadie de la mesa puede ser candidato. Si lo es, le sustituye su suplente. Artículo 73 del ET.'],
['Votación',11,'La mesa electoral: funciones y derecho de presencia','La mesa vigila todo el proceso, preside la votación, resuelve reclamaciones, hace el escrutinio y levanta acta. Artículo 74 del ET.\nMaterial: censo, urna, papeletas y sobres, actas.\nCada candidatura puede nombrar interventores. La empresa puede designar un representante que asista a la votación y al escrutinio, pero ASISTIR no es mirar qué vota nadie.\nEl voto es personal, directo, libre y secreto. Cabe el voto por correo. Artículos 69.1, 73.5 y 75 del ET; artículo 10 del RD 1844/1994.'],
['Votación',12,'Escrutinio: votos válidos, en blanco y nulos','El escrutinio es público y empieza inmediatamente después de votar. El presidente lee en voz alta las papeletas. Artículo 75 del ET.\nPapeleta | Cómo cuenta\nPapeleta oficial de una lista, sin alteraciones | Válida\nSobre vacío | Voto en blanco (válido, pero no es de ninguna lista)\nDos papeletas iguales de la misma lista en un sobre | Un solo voto válido\nPapeletas de listas distintas en un sobre | Nula\nNombres tachados o añadidos | Nula\nDibujos, insultos o recetas | Nula\nPapeleta de una lista no proclamada | Nula','REVISAR: la casuística de nulidad se resuelve por laudos y sentencias con criterio de conservación del voto. La tabla recoge los supuestos habituales en clase; contrástala con tu material.'],
['Votación',13,'La regla del 5 %','En el comité de empresa, la lista que no alcance el 5 % de los votos EN SU COLEGIO se queda sin puestos.\nSe mira colegio por colegio.\nEsta regla no se aplica a las elecciones a delegados de personal. Artículo 71.2.b del ET.'],
['Votación',14,'Atribución de puestos: cociente y restos mayores','1. Quita las listas que no lleguen al 5 %.\n2. Calcula el cociente: votos válidos / puestos a cubrir.\n3. Divide los votos de cada lista entre el cociente. La parte entera son sus puestos.\n4. Los puestos que sobren van, de uno en uno, a las listas con mayor resto.\nEjemplo: 5 puestos, 100 votos, A tiene 57 y B tiene 43. Cociente 20. A: 2 y resta 17. B: 2 y resta 3. El quinto es para A: 3 y 2.\nArtículo 71.2.b del ET; artículo 12 del RD 1844/1994.','REVISAR: hay criterios distintos sobre si el cociente se calcula con todos los votos válidos o excluyendo los votos en blanco y los de las listas por debajo del 5 %. Los datos del juego dan el mismo resultado con ambos métodos. Si cambias los votos, compruébalo.'],
['Votación',15,'Impugnaciones','Las impugnaciones en materia electoral se tramitan por un procedimiento arbitral. Se puede impugnar, entre otras causas, por vicios graves que afecten a las garantías del proceso y alteren el resultado, o por falta de capacidad o legitimidad de los candidatos elegidos. Artículo 76 del ET.'],
['Vida del comité',16,'Funciones','El comité y los delegados reciben información, son consultados, emiten informes, vigilan el cumplimiento de la normativa laboral y de prevención, negocian y pueden ejercer acciones administrativas y judiciales.\nTienen deber de sigilo sobre lo que se les comunique como reservado. Artículos 62.2, 64 y 65 del ET.'],
['Vida del comité',17,'Vacantes','Si un miembro del comité cesa por cualquier causa, el puesto se cubre AUTOMÁTICAMENTE con el siguiente trabajador de su misma lista. El puesto no se pierde ni pasa a otra lista. Artículo 67.4 del ET.\nEn delegados de personal, la vacante pasa al siguiente en número de votos.'],
['Garantías',18,'Garantías de los representantes','Garantía | En qué consiste\nExpediente contradictorio | Antes de sancionar por falta grave o muy grave hay que abrir expediente y oír al interesado y al comité o resto de delegados\nPrioridad de permanencia | Preferencia para quedarse en suspensiones o extinciones por causas económicas o tecnológicas, y en los traslados\nProtección frente al despido | No se le puede despedir ni sancionar por ejercer su representación, ni durante el mandato ni en el año siguiente\nNo discriminación | En promoción económica o profesional por razón de su cargo\nLibertad de expresión | Opinar y publicar información de interés laboral\nCrédito horario | Horas retribuidas para sus funciones\nArtículo 68 del ET.'],
['Garantías',19,'Crédito horario','Trabajadores | Horas al mes por representante\nHasta 100 | 15\nDe 101 a 250 | 20\nDe 251 a 500 | 30\nDe 501 a 750 | 35\nDesde 751 | 40\nEn Galletas Martínez (312 trabajadores): 30 horas al mes. Artículo 68.e del ET.'],
['Garantías',20,'Despido de representantes: nulo frente a improcedente','  | Despido NULO | Despido IMPROCEDENTE\nCuándo | Móvil discriminatorio o antisindical, o violación de derechos fundamentales | No se prueba la causa o faltan formalidades (por ejemplo, el expediente contradictorio)\nQué pasa | Readmisión inmediata y obligatoria | Readmisión o indemnización de 33 días por año, máx. 24 mensualidades (con régimen transitorio para contratos anteriores al 12-2-2012)\nQuién elige | Nadie: hay que readmitir | Por regla general, la empresa. Si es representante, ELLA O ÉL\nSalarios de tramitación | Sí | Si es representante, sí, opte por lo que opte\nArtículos 55 y 56 del ET; artículos 108, 110 y 113 de la LRJS.'],
['Garantías',21,'La prueba en el juicio','Si quien demanda aporta indicios serios de que se han vulnerado sus derechos fundamentales, es la empresa quien tiene que demostrar una justificación objetiva, razonable y ajena a esa vulneración.\nLa cercanía en el tiempo entre la actividad representativa y el despido es un indicio clásico.\nArtículos 96.1 y 181.2 de la LRJS.','REVISAR: con representantes no afiliados, la nulidad suele articularse por discriminación, garantía de indemnidad u otros derechos fundamentales, además del art. 68.c ET; no siempre por libertad sindical del art. 28.1 CE. El juego usa «motivación antisindical o discriminatoria».'],
['El traslado',22,'Traslado colectivo (art. 40)','El traslado que obliga a cambiar de residencia exige causas económicas, técnicas, organizativas o de producción.\nSi es colectivo (por ejemplo, afecta a todo un centro de más de 5 trabajadores), la empresa debe abrir antes un periodo de consultas con los representantes, de duración no superior a 15 días, sobre las causas, la posibilidad de evitarlo o reducirlo y las medidas para atenuar sus consecuencias, y entregar la documentación que lo justifica.\nAmbas partes deben negociar de buena fe.\nArtículo 40.1 y 40.2 del ET.','Si no hubiera representantes, las consultas se harían con una comisión ad hoc (art. 41.4 ET). El guion dramatiza el riesgo de no tener comité, pero la plantilla no quedaría del todo indefensa.'],
['El traslado',23,'Qué puede hacer la persona trasladada','Opción | Consecuencia\nAceptar | Se traslada, con compensación de gastos\nNo querer trasladarse | Puede extinguir su contrato con 20 días de salario por año de servicio, prorrateando por meses, con un máximo de 12 mensualidades\nNo estar de acuerdo con la causa | Puede impugnar ante el Juzgado de lo Social (20 días hábiles). Los representantes pueden plantear conflicto colectivo\nRepresentantes | Tienen prioridad de permanencia\nArtículo 40 y 68.b del ET; artículos 59.4 ET, 138 y 153 LRJS.','REVISAR: el número de apartado del art. 40 que recoge la prioridad de permanencia ha cambiado entre versiones; en el juego se cita «40 y 68.b» sin apartado.'],
])

import sys
for f in sorted(__import__('glob').glob('/home/claude/build/cap*.py')):
    n=int(f.split('cap')[-1].split('.')[0])
    if len(sys.argv)<2 or n<=int(sys.argv[1]): exec(open(f).read())

wb=Workbook(); wb.remove(wb.active)
for nombre,(cols,filas) in H.items():
    ws=wb.create_sheet(nombre)
    if 'nota_profesor' not in cols and nombre in ('interfaz','personajes','objetos','fondos','interacciones'):
        pass
    ws.append(cols)
    for f in filas: ws.append([None if v=='' else v for v in f])
    for c in ws[1]:
        c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',start_color='3B2A5E')
    for i,c in enumerate(cols):
        L=ws.cell(1,i+1).column_letter
        larg=max([len(str(c))]+[len(str(f[i])) for f in filas])
        ws.column_dimensions[L].width=min(max(12,larg+2),70)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top')
            if isinstance(c.value,str) and 'REVISAR' in c.value: c.fill=PatternFill('solid',start_color='FFE08A')
    ws.freeze_panes='A2'
wb.save('/home/claude/folipe/datos/contenidos.xlsx')
print({k:len(v[1]) for k,v in H.items()})
