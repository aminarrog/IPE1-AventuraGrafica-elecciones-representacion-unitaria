mas('interfaz',[
('mini_lista_titulo','Forma la lista cerrada'),
('lista_instrucciones','Colegio de {colegio}: {puestos} puestos a cubrir. Toca los nombres que van en tu lista y pulsa Comprobar.'),
('lista_contador','Nombres en la lista: {n}'),
('lista_pregunta','Lista del colegio de {colegio} ({puestos} puestos)'),
('lista_cortos','{n} nombres: faltan para cubrir los {puestos} puestos'),
('lista_ok','{n} nombres, todos elegibles y de este colegio'),
('lista_correcta','Al menos {puestos} personas elegibles y de ese colegio'),
('lista_exp_cortos','La lista debe contener, como mínimo, tantos nombres como puestos a cubrir.'),
('lista_reintentar','Esa lista no pasa la mesa. Corrígela y vuelve a comprobar.'),
])
hoja('colegios',['colegio','puestos','artículo','página'],[['técnicos y administrativos',3,'71.2.a ET',8],['operarios',10,'71.2.a ET',8]])
T_,O_='técnicos y administrativos','operarios'
def c(n,col,ok,det,exp,art='69.2 ET',pag=6): return [n,col,ok,det,exp,art,pag]
v='Elegible y de este colegio.'
hoja('candidatos',['nombre','colegio','incluible','detalle','explicación','artículo','página'],[
c('Ramiro Cano',T_,'si','Administración · 63 años · 34 años en la empresa',v),
c('Encarna Luz',T_,'si','Laboratorio · 38 años · 9 años',v),
c('Iván Prieto',T_,'si','Informática · 29 años · 3 años',v),
c('Begoña Sanz',T_,'si','Contabilidad · 50 años · 18 años',v),
c('Dolores Peña',T_,'no','Archivo · 45 años · 5 meses','Solo tiene 5 meses de antigüedad: vota, pero no es elegible.'),
c('Puri Blanco',O_,'si','Hornos · 52 años · 25 años',v),
c('Maricarmen Soto',O_,'si','Envasado · 41 años · 14 años',v),
c('Paco Morcillo',O_,'si','Amasado · 47 años · 20 años',v),
c('Folipe',O_,'si','Hornos · 29 años · 6 años',v),
c('Nerea Gil',O_,'si','Envasado · 18 años · 6 meses',v),
c('Moha El Amrani',O_,'si','Almacén · 33 años · 7 años',v),
c('Toñi Vidal',O_,'si','Glaseado · 44 años · 11 años',v),
c('Chema Rey',O_,'si','Hornos · 57 años · 30 años',v),
c('Sara Medina',O_,'si','Amasado · 26 años · 2 años',v),
c('Lolo Pardo',O_,'si','Envasado · 39 años · 5 años',v),
c('Rocío Ñíguez',O_,'si','Reparto · 31 años · 4 años',v),
c('Jonathan Vega',O_,'no','Envasado · 17 años · 3 años','Tiene 17 años: vota, pero para ser candidato hay que tener 18.'),
c('Eustaquio Bigotini',O_,'no','Ubicación desconocida · 44 años · 2 semanas','Dos semanas de antigüedad. Ni vota ni es elegible.'),
c('Begoña Sanz (otra vez, disfrazada)',O_,'no','Contabilidad · lleva un gorro de hornero encima','Pertenece al colegio de técnicos y administrativos. Cada lista se forma con personas de su colegio.','71 ET',7),
])

esc('c2a',2,'retos','archivo','','','r201 | r202 | r203 | r204 | r205','','','','c2b','Averigua qué se elige en cada empresa... y qué se elige en la tuya.','Dos tablas del Manual: páginas 2 y 3. La frontera entre delegados y comité está en los 50 trabajadores.')
O3='No le corresponde ningún representante | 1 delegado/a de personal, solo si lo deciden por mayoría | 3 delegados de personal | Comité de empresa de 9 miembros'
reto('r201',2,'opcion','puri','Ronda rápida. Churros La Grasa S.L. tiene 9 trabajadores. ¿Qué les corresponde?',O3,'1 delegado/a de personal, solo si lo deciden por mayoría','Entre 6 y 10 trabajadores puede haber un delegado si así lo deciden por mayoría: es voluntario.','62.1 ET',2)
reto('r202',2,'opcion','puri','Mantecados Hermanas Polvorón tiene 38 trabajadores. ¿Qué les corresponde?',O3,'3 delegados de personal','De 31 a 49 trabajadores: tres delegados de personal.','62.1 ET',2)
reto('r203',2,'opcion','puri','Rosquillas Industriales del Henares tiene 140 trabajadores. ¿Qué les corresponde?',O3,'Comité de empresa de 9 miembros','Desde 50 trabajadores hay comité. De 101 a 250, el comité tiene 9 miembros.','63 y 66.1 ET',3)
reto('r204',2,'numero','folipe','Yo pensaba elegir un par de delegados y a casa. Pero somos 312. Consulta el Manual: ¿de cuántos miembros es nuestro comité de empresa?','','13','De 251 a 500 trabajadores, el comité de empresa tiene 13 miembros.','66.1 ET',3)
reto('r205',2,'opcion','esceptica','Un señor me ha dicho que para qué un comité, si en la fábrica ya podría haber una sección sindical. ¿Es lo mismo?',
 'Sí, son dos nombres para el mismo órgano | No: el comité lo elige toda la plantilla y representa a todos; la sección sindical la forman los afiliados a un sindicato | No: el comité solo representa a quienes le votaron | Sí, pero la sección sindical necesita más de 500 trabajadores',
 'No: el comité lo elige toda la plantilla y representa a todos; la sección sindical la forman los afiliados a un sindicato','Delegados de personal y comité son representación unitaria. Secciones y delegados sindicales son representación sindical, regulada en la LOLS.','61 y 63 ET; 8 y 10 LOLS',4)

esc('c2b',2,'retos','archivo','','','r206 | r207','','','','c2c','Reparte los 13 puestos del comité entre los dos colegios.','Regla de tres: 13 puestos x trabajadores del colegio / 312.')
reto('r206',2,'numero','folipe','Somos 72 técnicos y administrativos y 240 operarios. De los 13 puestos del comité, ¿cuántos corresponden al colegio de técnicos y administrativos?','','3','13 x 72 / 312 = 3. Los puestos se reparten en proporción a los trabajadores de cada colegio.','71.1 ET',7)
reto('r207',2,'numero','folipe','¿Y cuántos puestos corresponden al colegio de operarios?','','10','13 x 240 / 312 = 10.','71.1 ET',7)

esc('c2c',2,'lista','archivo','','','r208 | r209 | r210','','','','c2d','Forma las dos listas cerradas sin dejarte enredar.','Mínimo tantos nombres como puestos, pueden ir más. Cada persona en su colegio, con 18 años y 6 meses.')
reto('r208',2,'opcion','trabajador_generico_5','Folipe, hazme caso: en la lista de operarios se ponen cinco nombres, la mitad de los puestos. Echa a los demás, que hacen bulto.',
 'Vale, cinco y nos ahorramos tinta | Ni hablar: la lista debe tener como mínimo tantos nombres como puestos, así que diez | Tienen que ser exactamente trece, uno por miembro del comité | Con uno basta: si gana, ya buscaremos a los otros',
 'Ni hablar: la lista debe tener como mínimo tantos nombres como puestos, así que diez','Cada lista debe contener, como mínimo, tantos nombres como puestos a cubrir en su colegio.','71.2.a ET',8)
reto('r209',2,'opcion','trabajador_generico_4','Para técnicos hay 3 puestos, así que está prohibido poner 4 nombres. Tienes que borrar a Iván. Me cae fatal, pero esa es otra historia.',
 'Es verdad, la lista tiene que ser exacta. Adiós, Iván | Falso: tres es el mínimo. La lista puede llevar más nombres | Falso: hay que poner el doble de nombres que de puestos | Es verdad, pero podemos pegar a Iván a otro candidato',
 'Falso: tres es el mínimo. La lista puede llevar más nombres','El número de puestos es el mínimo de nombres de la lista, no el máximo.','71.2.a ET',8)
reto('r210',2,'opcion','trabajador_generico_2','Pues como se raje un solo candidato antes de la votación, vuestra lista de diez queda anulada entera. Mejor ni os presentéis.',
 'Tienes razón, nos vamos a casa | Falso: una renuncia antes de la votación no anula la lista mientras conserve al menos el 60 % de los puestos a cubrir | Falso: se puede sustituir por cualquiera durante el escrutinio | Cierto, salvo que el que se raje deje una nota',
 'Falso: una renuncia antes de la votación no anula la lista mientras conserve al menos el 60 % de los puestos a cubrir','La renuncia antes de la votación no suspende el proceso ni anula la candidatura si permanece con al menos el 60 % de los puestos a cubrir (6 de 10).','71.2.a ET',8)

esc('c2d',2,'aventura','archivo','folipe@110,176,36 | borjamari@246,168,38 | puri@40,160,36','mocasines@246,178,22 | palo_golf@282,150,26 | manual@172,110,20','','ind_mocasines & ind_palo & ind_carretilla & borja_resuelto','c2_borja_intro','','c2e',
 'Hay un mozo de almacén nuevo que quiere ir en tu lista. Reúne 3 indicios y decide qué hacer.','Mira sus zapatos, mira su «herramienta de trabajo» y habla con él de su oficio. Con los tres indicios, vuelve a hablarle.')
D('c2_borja_intro','c2d','borjamari','Qué tal, proletariado. Soy Borja... digo, un mozo de almacén de toda la vida. Vengo a ir en vuestra lista, o sea, de número uno.')
inter('c2d',[
 ['manual','mirar','','c1_manual_coger'],['manual','coger','','c1_manual_coger'],['manual','usar','','c1_manual_coger'],
 ['mocasines','mirar','','c2_moc'],['mocasines','coger','','c2_moc2'],
 ['palo_golf','mirar','','c2_palo'],['palo_golf','coger','','c2_palo2'],
 ['borjamari','mirar','','c2_borja_mirar'],
 ['borjamari','hablar','!ind_carretilla','c2_borja_carretilla'],
 ['borjamari','hablar','ind_carretilla & !ind_mocasines','c2_borja_faltan'],
 ['borjamari','hablar','ind_carretilla & ind_mocasines & !ind_palo','c2_borja_faltan'],
 ['borjamari','hablar','ind_carretilla & ind_mocasines & ind_palo & !borja_resuelto','c2_borja_decidir'],
 ['puri','hablar','','c2_puri'],['puri','mirar','','c2_puri'],
])
D('c2_moc','c2d','folipe','Indicio uno: mocasines de ante con borlas. En un almacén donde el calzado de seguridad es obligatorio. Y sin calcetines.',ef='+ind_mocasines')
D('c2_moc2','c2d','borjamari','¿Perdona? Valen más que tu convenio.')
D('c2_palo','c2d','folipe','Indicio dos: un palo de golf. En la funda hay bordado: «Para mi sobrino favorito, con cariño, el tío Evaristo».',ef='+ind_palo')
D('c2_palo2','c2d','borjamari','Suelta el hierro siete, que te desnivelas.')
D('c2_borja_mirar','c2d','folipe','Moreno de febrero, manos de no haber levantado nunca nada más pesado que un aguacate.')
D('c2_borja_carretilla','c2d','folipe','Indicio tres. Le he preguntado dónde se aparca la carretilla elevadora y me ha contestado: «Se la doy al aparcacoches».',ef='+ind_carretilla')
D('c2_borja_faltan','c2d','borjamari','¿Vas a seguir mirándome así o me apuntas ya? (Te faltan indicios. Mira con atención lo que trae puesto y lo que trae en la mano.)')
D('c2_puri','c2d','puri','A ese le cambié yo los pañales en la cena de empresa de 2002. Reúne pruebas, criatura.')
D('c2_borja_decidir','c2d','borjamari','Vale, sí, soy el sobrino. Trabajo aquí desde hace dos años, tengo 24... ¿Qué vas a hacer conmigo?',
 'Denunciarte: siendo familiar del jefe, tienes prohibido presentarte a estas elecciones. | No incluirte en mi lista. Si cumples los requisitos, puedes presentarte por otra candidatura, con tus avales. | Meterte de número uno. La ley me obliga a admitir a cualquiera que lo pida. | Quitarte el derecho a votar hasta que te pongas calcetines.',
 'c2_borja_m1 | c2_borja_ok | c2_borja_m2 | c2_borja_m3','-50 | 100 | -50 | -50',
 exp='Ser sobrino del jefe no es causa de inelegibilidad: con 18 años y 6 meses puede presentarse por otra lista. Pero quien confecciona una lista decide a quién incluye en ella.',art='69.2 y 69.3 ET',pag=9)
D('c2_borja_m1','c2d','borjamari','¿En qué artículo, figura? El parentesco, por sí solo, no me lo impide. Piensa otra vez.',dest='c2_borja_decidir')
D('c2_borja_m2','c2d','borjamari','¿En serio? Qué fácil... Espera, hasta yo sé que eso no es así. Piensa otra vez.',dest='c2_borja_decidir')
D('c2_borja_m3','c2d','borjamari','El sufragio no depende del calcetín, o sea. Piensa otra vez.',dest='c2_borja_decidir')
D('c2_borja_ok','c2d','borjamari','Pues montaré mi propia lista: «Mocasines por el Cambio». Con mis avales y todo. Nos vemos en las urnas.',ef='+borja_resuelto')

esc('c2e',2,'retos','archivo','','','r211 | r212','','','','c3a','Calcula los avales que necesita una candidatura independiente.','Página 9 del Manual. La palabra clave es «triple».')
reto('r211',2,'numero','borjamari','A ver, proletario ilustrado: si me presento como candidatura independiente por el colegio de operarios, que elige 10 puestos, ¿cuántas firmas de avales necesito como mínimo?','','30','Las candidaturas de trabajadores necesitan firmas de electores de su centro y colegio equivalentes, al menos, al triple de los puestos a cubrir: 10 x 3 = 30.','69.3 ET',9)
reto('r212',2,'numero','borjamari','¿Y para presentarme en el de técnicos y administrativos, que elige 3 puestos?','','9','El triple de los puestos a cubrir: 3 x 3 = 9 firmas de electores de ese colegio.','69.3 ET',9)
