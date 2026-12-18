# ================= CAPÍTULO 1: Unidos o hechos migas =================
PF='folipe'; PR='profe_ipe'
def N_(id,e,p,texto,dest='',ef='',cond=''): D(id,e,p,texto,dest=dest,ef=ef,cond=cond)
# ---- fase a) convencer ----
esc('c1a',1,'aventura','comedor','folipe@160,162,36 | esceptica@62,148,36 | cobarde@248,144,36 | bocadillos@296,168,38','manual@132,114,20 | galleta@178,114,14 | bocadillo@204,114,22?!tiene_bocata | maquina@292,118,34 | tablon@74,96,38 | reloj_fichar@24,100,14','','conv_esceptica & conv_cobarde & conv_bocadillos','c1_intro','c1_unidos','c1b',
 'a) Convence a Maricarmen, a Anselmo y a Paco de votar para nombrar representantes.','Elige «Hablar» y toca a cada compañero: Folipe irá hasta él. Paco no escucha con el estómago vacío: coge algo de la mesa y dáselo.')
N_('c1_intro','c1a',PF,'Don Evaristo nos quiere mandar a 600 km. Somos 312 y no tenemos ni un representante. Me leí el Estatuto por error y ahora soy el que más sabe. Qué miedo.','c1_intro2')
N_('c1_intro2','c1a',PR,'¡Folipe! ¡Siéntate derecho! Objetivo uno: CONVENCE a tus compañeros de que voten para nombrar representantes. Y no mastiques chicle.','c1_intro3')
N_('c1_intro3','c1a',PF,'Ya está otra vez. Años después y sigue sin dejarme en paz. Necesito volver a terapia.','c1_intro4')
N_('c1_intro4','c1a',PF,'Bueno, a lo que iba: Maricarmen, Anselmo y Paco. Puedo ir hasta ellos andando, que todavía tengo piernas.')
inter('c1a',[
 ['manual','mirar','','c1_manual_mirar'],['manual','coger','','c1_manual_coger'],['manual','usar','','c1_manual_coger'],['manual','hablar','','c1_manual_hablar'],
 ['galleta','mirar','','c1_galleta'],['galleta','coger','','c1_galleta2'],['galleta','hablar','','c1_galleta3'],
 ['bocadillo','mirar','','c1_boc_mirar'],['bocadillo','coger','','c1_boc_coger'],
 ['maquina','mirar','','c1_maq_mirar'],['maquina','coger','','c1_maq_coger'],['maquina','usar','','c1_maq_usar'],['maquina','hablar','','c1_maq_hablar'],
 ['tablon','mirar','','c1_tab_mirar'],['tablon','coger','','c1_tab_coger'],
 ['reloj_fichar','mirar','','c1_rel_mirar'],['reloj_fichar','usar','','c1_rel_usar'],
 ['folipe','mirar','','c1_yo'],
 ['esceptica','mirar','','c1_esc_mirar'],['esceptica','hablar','!conv_esceptica','c1_esc'],['esceptica','hablar','conv_esceptica','c1_esc_ya'],['esceptica','dar:bocadillo','','c1_esc_boc'],
 ['cobarde','mirar','','c1_cob_mirar'],['cobarde','hablar','!conv_cobarde','c1_cob'],['cobarde','hablar','conv_cobarde','c1_cob_ya'],['cobarde','dar:bocadillo','','c1_cob_boc'],
 ['bocadillos','mirar','','c1_paco_mirar'],['bocadillos','hablar','!paco_comido','c1_paco_hambre'],['bocadillos','dar:bocadillo','','c1_paco_come'],['bocadillos','usar:bocadillo','','c1_paco_come'],['bocadillos','hablar','paco_comido & !conv_bocadillos','c1_paco'],['bocadillos','hablar','conv_bocadillos','c1_paco_ya'],
])
N_('c1_manual_mirar','c1a',PF,'Mi viejo libro de IPE I, de cuando estudié FP. Subrayado en tres colores y con una mancha de cocido de 2012.','c1_manual_mirar2')
N_('c1_manual_mirar2','c1a',PR,'¡Folipe! ¡Los libros se estudian, no se contemplan! ¡Y se subraya con regla!','c1_manual_mirar3')
N_('c1_manual_mirar3','c1a',PF,'Sigo oyendo la voz de mi profesora. Han pasado años. Creo que necesito volver a terapia.')
N_('c1_manual_coger','c1a',PF,'Voy a abrir mi libro de IPE I. Si me tiembla la mano es de la emoción.','c1_manual_coger2',cond='!libro_abierto')
N_('c1_manual_coger2','c1a',PR,'¡Folipe! ¡Página seis! ¡Y siéntate derecho, que parece que llevas el delantal de sombrero!','c1_manual_coger3')
N_('c1_manual_coger3','c1a',PF,'Otra vez... Si me examina de memoria, me hundo. Mejor consulto el libro.',ef='manual | +libro_abierto')
N_('c1_manual_coger','c1a',PF,'Otra consulta al libro de IPE I. Que no me oiga la profe...',ef='manual',cond='libro_abierto')
N_('c1_manual_hablar','c1a',PF,'Libro, ¿tú me entiendes? ... Silencio. Igual que mi profesora cuando suspendía.')
N_('c1_galleta','c1a',PF,'Una galleta que lleva aquí desde la Transición. Creo que tiene antigüedad suficiente para ser elegible.')
N_('c1_galleta2','c1a',PF,'La cojo. Me mira. La suelto. Ya ha sufrido bastante.')
N_('c1_galleta3','c1a',PF,'Compañera galleta, ¿te unes a la lucha? ... Lo tomaré como una abstención.')
N_('c1_boc_mirar','c1a',PF,'Un bocadillo de chorizo. Tiene una capacidad de movilización muy superior a la mía.')
N_('c1_boc_coger','c1a',PF,'Requisado por causas organizativas.',ef='+item:bocadillo | +tiene_bocata')
N_('c1_maq_mirar','c1a',PF,'La máquina expendedora. Se tragó mi moneda en 2019 y todavía no me ha pedido perdón.')
N_('c1_maq_coger','c1a',PF,'Pesa trescientos kilos y está atornillada. Yo, por desgracia, también.')
N_('c1_maq_usar','c1a',PF,'Meto una moneda imaginaria. La máquina me ignora con una dignidad que ya quisiera el comité.')
N_('c1_maq_hablar','c1a',PF,'Buenos días. ¿Papas fritas? ... Ha sonado un clonc. Lo interpreto como un no.')
N_('c1_tab_mirar','c1a',PF,'«Cesta de Navidad: cancelada por obras». Y debajo, en rotulador rojo: «TRASLADO A 600 KM. Más información, ninguna.» Y un cartel de «Se busca gato». No sabía que teníamos gato.','c1_tab_mirar2')
N_('c1_tab_mirar2','c1a',PR,'¡Los comunicados se leen COMPLETOS, Folipe! Hasta la letra pequeña. Sobre todo la letra pequeña.')
N_('c1_tab_coger','c1a',PF,'No arranco el aviso. Es lo único que demuestra que Don Evaristo ha puesto algo por escrito.')
N_('c1_rel_mirar','c1a',PF,'El reloj de fichar. En el casillero hay dos tarjetas nuevas, sin estrenar. Qué raro, nadie ha fichado con ellas.')
N_('c1_rel_usar','c1a',PF,'Ficho. Pitido. Ya llevo cuatro horas trabajadas y no he trabajado nada. Esto sí que es productividad.')
N_('c1_yo','c1a',PF,'Soy yo. Torpe, pero con fundamento jurídico.')
N_('c1_esc_mirar','c1a',PF,'Maricarmen. Le dijeron que había cesta de Navidad y pidió verlo por escrito.')
N_('c1_cob_mirar','c1a',PF,'Anselmo. Una vez le dio la razón al microondas por no discutir.')
N_('c1_paco_mirar','c1a',PF,'Paco. Su horizonte vital mide 25 centímetros y lleva chorizo.')
N_('c1_esc_boc','c1a','esceptica','¿Intentas comprarme con embutido? Eso es caciquismo, Folipe.')
N_('c1_cob_boc','c1a','cobarde','No, gracias. ¿Y si luego me lo descuentan de la indemnización?')
D('c1_esc','c1a','esceptica','¿Un comité? ¿Y eso de qué sirve, si el jefe va a hacer lo que le dé la gana?',
 'El comité podrá vetar cualquier decisión de Don Evaristo y quedarse su caballo. | Sin representantes no hay quien le exija causas, documentos y un periodo de consultas en condiciones antes de trasladarnos. | Servir, no sirve. Pero dan un pin muy bonito.',
 'c1_esc_m1 | c1_esc_ok | c1_esc_m2','-50 | 100 | -50',exp='Los representantes no tienen derecho de veto, pero sí derechos de información, consulta y negociación. En un traslado colectivo, la empresa debe consultar con ellos y documentar la causa.',art='64 y 40.2 ET',pag=22)
N_('c1_esc_m1','c1a','esceptica','Vetar, dice. Y yo soy la reina de Saba. Otra vez.','c1_esc')
N_('c1_esc_m2','c1a','esceptica','Pines ya tengo. Uno de Naranjito. Otra vez.','c1_esc')
N_('c1_esc_ok','c1a','esceptica','Que tengan que enseñar los papeles... Eso me gusta. Me gusta muchísimo. Cuenta conmigo.',ef='+conv_esceptica')
N_('c1_esc_ya','c1a','esceptica','Ya te he dicho que sí. No lo estropees hablando.')
D('c1_cob','c1a','cobarde','¿Y si me meto en esto y me despiden? Tengo una hipoteca y un hámster con gustos caros.',
 'Tranquilo: los representantes tienen garantías, y no se les puede despedir por ejercer su función ni durante el mandato ni en el año siguiente. | Si te despiden, te escondes en un horno hasta que se les pase. | Tranquilo: a un representante no se le puede despedir nunca, haga lo que haga.',
 'c1_cob_ok | c1_cob_m1 | c1_cob_m2','100 | -50 | -50',exp='El art. 68 protege frente al despido o la sanción basados en el ejercicio de la representación, durante el mandato y el año siguiente. No es inmunidad: se le puede despedir por otras causas reales.',art='68.c ET',pag=18)
N_('c1_cob_m1','c1a','cobarde','Ya lo he intentado. Se está calentito, pero no es una estrategia. ¿Algo mejor?','c1_cob')
N_('c1_cob_m2','c1a','cobarde','¿Nunca? ¿Y si incendio la fábrica montando un flan? Creo que me engañas.','c1_cob')
N_('c1_cob_ok','c1a','cobarde','¿Hay un artículo que me protege? Es lo más bonito que me han dicho nunca. Me apunto. Flojito, pero me apunto.',ef='+conv_cobarde')
N_('c1_cob_ya','c1a','cobarde','Estoy siendo valiente. No me interrumpas, que se me pasa.')
N_('c1_paco_hambre','c1a','bocadillos','Te oigo mover la boca, Folipe, pero solo escucho «bocadillo».')
N_('c1_paco_come','c1a','bocadillos','Ñam. Recupero la visión. Háblame, compañero, tienes toda mi atención durante once minutos.',ef='+paco_comido | -item:bocadillo')
D('c1_paco','c1a','bocadillos','A ver. ¿Por qué tengo yo que votar a nadie, si puedo quedarme comiendo?',
 'Porque votar es obligatorio y, si no vas, te embargan el chorizo. | Porque si cada uno va por su lado, nos pican uno a uno. Con representantes elegidos por todos, negociamos juntos y cuanto antes. | Porque solo los afiliados a un sindicato tienen derecho a representante.',
 'c1_paco_m1 | c1_paco_ok | c1_paco_m2','-50 | 100 | -50',exp='Votar es un derecho, no una obligación. Y la representación unitaria la eligen todos los trabajadores, afiliados o no.',art='61 y 69.1 ET',pag=1)
N_('c1_paco_m1','c1a','bocadillos','Mi chorizo es inembargable. Además, votar es un derecho, creo. Prueba otra vez.','c1_paco')
N_('c1_paco_m2','c1a','bocadillos','Yo solo estoy afiliado a la charcutería. ¿No era para todos? Prueba otra vez.','c1_paco')
N_('c1_paco_ok','c1a','bocadillos','Negociar juntos... Se podría negociar un descanso para el segundo bocadillo. Soy de los vuestros.',ef='+conv_bocadillos')
N_('c1_paco_ya','c1a','bocadillos','Hasta la victoria, y después la merienda.')
N_('c1_unidos','c1a',PF,'¡Somos cuatro! La asamblea acuerda por mayoría promover elecciones.','c1_unidos2')
N_('c1_unidos2','c1a',PR,'Objetivo uno, cumplido. No ha estado mal, Folipe. Vamos con el censo: sin censo limpio no hay elecciones válidas.')

# ---- fase b) censo ----
esc('c1b',1,'clasificar','comedor','','','','','c1_censo_intro','','c1c','b) Revisa cuántos electores y elegibles hay, ficha por ficha.','Dos preguntas por ficha. Para votar: 16 años y 1 mes. Para ser candidato: 18 años y 6 meses. Hay que cumplir edad Y antigüedad. Y pulsa Mirar en los recién llegados.')
N_('c1_censo_intro','c1b',PR,'Objetivo dos, Folipe: ¿cuántos electores y cuántos elegibles hay? Revisa el censo ficha a ficha. Para votar, 16 años y un mes. Para ser elegido, 18 años y seis meses. Y apúntalo, que luego pregunto.','c1_censo_intro2')
N_('c1_censo_intro2','c1b',PF,'Lo sé, lo sé. Lo oigo hasta en la ducha. Pero huele raro: justo cuando se habla de elegir representantes, ha entrado gente nueva...')
B1='Contratado hace dos semanas, justo cuando se habló de elegir representantes. Fichajes: cero. Nadie lo ha visto por la fábrica. Luce un bigote negro enorme con un extremo despegado.'
B2='Contratado hace dos semanas. Su taquilla está vacía, su mono sigue con la etiqueta puesta y su silla huele a nuevo. Fichajes: cero. Mismo bigote, misma pegatina.'
B3='Contratado hace dos semanas como «técnico en asentir». Fichajes: cero. Lleva el mismo bigote postizo, pero este está pegado con prisas.'
BX='Lleva dos semanas en la empresa: no llega al mes de antigüedad, así que ni vota ni es elegible. Que no venga a trabajar, que lo haya contratado el jefe o que sea de la familia no es la causa legal: la causa es la antigüedad.'
A='69.2 ET'
mas('censo',[
['Maricarmen Soto',41,168,'operarios','Quiere ver las actas. Todas.','no','ambos','Uniforme planchado, ceja levantada. Ningún bigote.','Supera los 18 años y los 6 meses.',A,6],
['Anselmo Ruiz',35,60,'operarios','Firma donde le digan, temblando.','no','ambos','Foto movida: le asustó el flash. Sin bigote.','Supera los 18 años y los 6 meses.',A,6],
['Paco Morcillo',47,240,'operarios','En observaciones pone: bocadillo.','no','ambos','Bigote auténtico, con migas auténticas. Lleva veinte años aquí.','Tiene bigote, sí, pero es suyo y tiene 20 años de antigüedad. El bigote no decide nada.',A,6],
['Jonathan Vega',17,36,'operarios','Entró de aprendiz con 14 ganas y 1 patinete.','no','vota','Acné reglamentario. Sin bigote, por razones biológicas.','Caso trampa: le sobra antigüedad (3 años), pero tiene 17 años. Vota, pero no puede ser candidato hasta los 18.',A,6],
['Dolores Peña',45,5,'técnicos y administrativos','Ya ha reorganizado el archivo dos veces.','no','vota','Gafas colgadas de una cadenita. Sin bigote.','Caso trampa: la edad le sobra, pero con 5 meses no llega a los 6. Puede votar. (Salvo que el convenio rebajara la antigüedad; aquí no lo hace.)',A,6],
['Nerea Gil',18,6,'operarios','Se sabe el Estatuto en TikToks.','no','ambos','Pelo azul, sonrisa de recién llegada a la mayoría de edad. Sin bigote.','Caso trampa: 18 años y 6 meses justos. El mínimo se cumple con esa cifra exacta.',A,6],
['Ramiro Cano',63,410,'técnicos y administrativos','Vio inventar la galleta María.','no','ambos','Lápiz en la oreja desde 1992. Sin bigote.','Cumple de sobra edad y antigüedad. No hay edad máxima.',A,6],
['Puri Blanco',52,300,'operarios','Ha dicho: ya era hora.','no','ambos','Moño morado. Mira a la cámara como si la cámara le debiera dinero.','Cumple edad y antigüedad.',A,6],
['Lucía Ferrer',23,2,'técnicos y administrativos','Pregunta si esto es lo normal aquí.','no','vota','Cara de primera semana de prácticas que ya va por el segundo mes. Sin bigote.','Con 2 meses supera el mes exigido para votar, pero no los 6 para ser candidata.',A,6],
['Eustaquio Bigotini',44,0.5,'operarios','Afición: votar a Don Evaristo.','sí','ninguno',B1,BX,A,6,'0,5 meses = dos semanas. Contratado fantasma.','Bajo el bigote hay un señor que no conoce nadie. Dice que le pagan por «estar ilocalizable» y que, con suerte, no le llamen a las reuniones.',''],
['Segismundo Mostacho',39,0.5,'operarios','Trae una carta de recomendación escrita por Don Evaristo en papel de Don Evaristo.','sí','ninguno',B2,BX,A,6,'0,5 meses = dos semanas. Contratado fantasma.','Sin el bigote es un señor que pregunta qué día cobra y dónde está la fábrica.',''],
['Fulgencio Pelillos',51,0.5,'técnicos y administrativos','Cargo: técnico en asentir.','sí','ninguno',B3,BX,A,6,'0,5 meses = dos semanas. Es el cuñado del jefe: contratarlo no es ilegal, no cumple la antigüedad.','Tiras del bigote. ¡Ay! Debajo aparece la barbilla inconfundible de la familia Martínez. Es Fulgencio, el CUÑADO de Don Evaristo, el de las barbacoas. Sale en la foto de la boda del despacho.','sí'],
])
# ---- fase b2) justificación legal ----
esc('c1c',1,'retos','comedor','','','r101 | r102','','c1_reto_intro','','c1d','Justifica legalmente lo que acabas de descubrir.','Pregúntate qué requisito del art. 69.2 les falta. Un bigote no aparece en el Estatuto.')
N_('c1_reto_intro','c1c',PR,'Ahora justifícalo, Folipe. Con la ley en la mano, no con el bigote.','c1_reto_intro2')
N_('c1_reto_intro2','c1c',PF,'Dos fantasmas y un cuñado, contratados a toda prisa. Voy a defender el censo con argumentos.')
reto('r101',1,'opcion','infiltrado_bigote','¿Con qué fundamento me quita usted del censo, joven? Llevo aquí toda la vida. Toda la vida de este bigote.',
 'Porque lleva un bigote postizo | Porque lo ha contratado Don Evaristo | Porque no alcanza la antigüedad mínima de un mes para votar ni la de seis para ser elegido | Porque me cae usted regular',
 'Porque no alcanza la antigüedad mínima de un mes para votar ni la de seis para ser elegido','El bigote es la pista. La causa legal es la antigüedad: con dos semanas no se es elector ni elegible.','69.2 ET',6)
reto('r102',1,'opcion','esceptica','Vale, Folipe. ¿Y quién dice que nosotros podemos convocar unas elecciones? ¿No tendrá que autorizarlas el jefe?',
 'Sí: solo se celebran si la empresa da su permiso | No: pueden promoverlas los propios trabajadores por acuerdo mayoritario, con preaviso a la empresa y a la oficina pública | Solo pueden promoverlas los sindicatos, nunca la plantilla | Las convoca el Juzgado de lo Social',
 'No: pueden promoverlas los propios trabajadores por acuerdo mayoritario, con preaviso a la empresa y a la oficina pública','Pueden promover elecciones los sindicatos legitimados y los trabajadores del centro por acuerdo mayoritario. A la empresa se le comunica, no se le pide permiso.','67.1 ET',5)

# ---- fase c) preguntas y candidatura ----
esc('c1d',1,'aventura','comedor','folipe@160,162,36 | puri@112,146,36 | esceptica@56,150,36 | cobarde@242,142,36 | bocadillos@290,168,38','manual@160,114,20 | tablon@74,96,38 | maquina@292,118,34','','preg_puri & preg_esceptica & preg_cobarde & preg_bocadillos','c1_cand_intro','c1_cand_fin','c2a',
 'c) Habla con tus compañeros, pregúntales y consigue que se unan a la candidatura.','Habla con los cuatro. Se pregunta, se informa y se respeta la respuesta: ni se presiona ni se apunta a nadie sin su permiso.')
N_('c1_cand_intro','c1d',PR,'Objetivo tres: habla con tus compañeros, hazles las preguntas oportunas y consigue que se unan a una candidatura para representar a los trabajadores. Y sin presionar, que luego hay denuncias.','c1_cand_intro2')
N_('c1_cand_intro2','c1d',PF,'Tacto. Mucho tacto. Yo tengo muchísimo tacto. (Se le cae una bandeja.)')
inter('c1d',[
 ['manual','mirar','','c1_manual_mirar'],['manual','coger','','c1_manual_coger'],['manual','usar','','c1_manual_coger'],
 ['tablon','mirar','','c1_tab_mirar'],['maquina','mirar','','c1_maq_mirar'],
 ['puri','hablar','!preg_puri','c1_puri'],['puri','hablar','preg_puri','c1_puri_ya'],
 ['esceptica','hablar','!preg_esceptica','c1_mari'],['esceptica','hablar','preg_esceptica','c1_mari_ya'],
 ['cobarde','hablar','!preg_cobarde','c1_ans'],['cobarde','hablar','preg_cobarde','c1_ans_ya'],
 ['bocadillos','hablar','!preg_bocadillos','c1_pac2'],['bocadillos','hablar','preg_bocadillos','c1_pac2_ya'],
])
D('c1_puri','c1d','puri','Llevo veinticinco años en los hornos. ¿Qué quieres, criatura?',
 'Te apunto de número dos. Ya he falsificado tu firma. | Vamos a presentar lista. ¿Te gustaría venir como candidata? | ¿Tú a tu edad estás para estos trotes?',
 'c1_puri_m1 | c1_puri_ok | c1_puri_m2','-50 | 100 | -50',exp='Ser candidato es voluntario y requiere aceptar. Cumplidos edad y antigüedad, no hay edad máxima.',art='69.2 ET',pag=6)
N_('c1_puri_m1','c1d','puri','Tú falsifica otra vez y te horneo. Pregúntamelo bien.','c1_puri')
N_('c1_puri_m2','c1d','puri','Acabo de levantar una mesa contigo encima. Pregúntamelo bien.','c1_puri')
N_('c1_puri_ok','c1d','puri','Voy. Y si hace falta, muerdo.',ef='+preg_puri')
N_('c1_puri_ya','c1d','puri','Que sí. Ve afilando el bolígrafo.')
D('c1_mari','c1d','esceptica','Te veo venir con cara de pedir algo.',
 'Si no vienes en la lista, pierdes el derecho a votar. | Quiero formar candidatura. ¿Te interesa estar o prefieres solo apoyar? | Para ir en la lista tienes que afiliarte a un sindicato.',
 'c1_mari_m1 | c1_mari_ok | c1_mari_m2','-50 | 100 | -50',exp='Se puede votar sin ser candidato. Y no hace falta estar afiliado: caben candidaturas de trabajadores avaladas con firmas.',art='69.2 y 69.3 ET',pag=9)
N_('c1_mari_m1','c1d','esceptica','¿En qué artículo? Te espero. ... Eso pensaba.','c1_mari')
N_('c1_mari_m2','c1d','esceptica','Mentira: cabe una candidatura de trabajadores con avales. Me he leído tu libro mientras hablabas.','c1_mari')
N_('c1_mari_ok','c1d','esceptica','Estar. Alguien tiene que desconfiar de vosotros desde dentro.',ef='+preg_esceptica')
N_('c1_mari_ya','c1d','esceptica','Sigo dentro. Sigo desconfiando.')
D('c1_ans','c1d','cobarde','Por favor no me preguntes lo que creo que me vas a preguntar.',
 'Sin presión, Anselmo. Puedes ir en la lista o quedarte en votarnos. ¿Qué prefieres tú? | O vienes en la lista o le cuento a todos lo del microondas. | Ya has dicho que sí antes, así que estás obligado a ser candidato.',
 'c1_ans_ok | c1_ans_m1 | c1_ans_m2','100 | -50 | -50',exp='Nadie está obligado a ser candidato ni puede ser coaccionado. Apoyar las elecciones no compromete a presentarse.',art='69 ET',pag=9)
N_('c1_ans_m1','c1d','cobarde','El microondas y yo llegamos a un acuerdo. Me estás coaccionando.','c1_ans')
N_('c1_ans_m2','c1d','cobarde','¿Obligado? Me estoy desmayando. Dime que no es verdad.','c1_ans')
N_('c1_ans_ok','c1d','cobarde','Prefiero... votaros. Desde una distancia prudencial. Gracias por preguntar.',ef='+preg_cobarde')
N_('c1_ans_ya','c1d','cobarde','Os voto. En braille, para que no me reconozcan.')
D('c1_pac2','c1d','bocadillos','Me han dicho que ser representante da horas retribuidas. ¿Son horas para merendar?',
 'Sí, treinta horas de merienda al mes. Ven. | Son horas retribuidas para funciones de representación. Si sabiendo eso te apetece, ¿vienes en la lista? | No hay horas de ningún tipo. Es puro sufrimiento.',
 'c1_pac2_m1 | c1_pac2_ok | c1_pac2_m2','-50 | 100 | -50',exp='El crédito horario son horas mensuales retribuidas para ejercer funciones de representación. Con 312 trabajadores, 30 horas.',art='68.e ET',pag=19)
N_('c1_pac2_m1','c1d','bocadillos','Es demasiado bonito para ser legal. Dime la verdad.','c1_pac2')
N_('c1_pac2_m2','c1d','bocadillos','Pues mi cuñado dice que sí hay. Míralo en el libro.','c1_pac2')
N_('c1_pac2_ok','c1d','bocadillos','Voy. Negociaré con el estómago lleno, que se negocia mejor.',ef='+preg_bocadillos')
N_('c1_pac2_ya','c1d','bocadillos','Ya estoy haciendo campaña. Puerta a puerta, por las neveras.')
N_('c1_cand_fin','c1d',PF,'Puri, Maricarmen, Paco y yo. Anselmo nos vota desde un búnker. Tenemos candidatura.','c1_cand_fin2')
N_('c1_cand_fin2','c1d',PR,'Aprobado, Folipe. Por los pelos... o por los bigotes, mejor dicho. Pasa al capítulo siguiente.','c1_cand_fin3')
N_('c1_cand_fin3','c1d',PF,'Gracias, profe. ¿Puedo dejar ya la terapia? ... No. Mejor no.')
