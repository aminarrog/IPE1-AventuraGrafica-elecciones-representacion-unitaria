mas('interfaz',[
('mini_duelo_titulo','Duelo de argumentos'),('mini_propuestas_titulo','La mesa de negociación'),
('duelo_ronda','Asalto {i} de {n}'),('duelo_barra','Posición negociadora: {n} %'),
('propuestas_instrucciones','Ya no hay traslado. Ahora, a por más. Elige exactamente {max} propuestas para poner sobre la mesa. Pedir la luna o amenazar sin base te hunde la posición.'),
('propuestas_contador','Elegidas: {n} de {max}'),('propuestas_faltan','Tienes que elegir exactamente {max} propuestas.'),
('propuestas_pregunta','Negociación: {carta}'),('propuestas_si','Ponerla sobre la mesa'),('propuestas_no','No ponerla sobre la mesa'),
('propuestas_perfecto','Tres propuestas con datos. Don Evaristo ha pedido un receso para llorar.'),('propuestas_con_fallos','Esto es lo que ha pasado con tu plataforma:'),
])
hoja('negociacion',['ronda','fase','argumento_jefe','carta','efecto','explicación','correcta','artículo','página','nota_profesor'])
def ng(r,f,j,cartas,art,pag,exp,nota=''):
    mas('negociacion',[[r,f,j,c,e,exp,ok,art,pag,nota] for c,e,ok in cartas])
ng(1,'A','Os traslado a todos el lunes. Lo he decidido en la ducha y no tengo que hablarlo con nadie.',[
 ['Peleas como un vendedor de rosquillas.',-15,'no'],['Es un traslado colectivo: antes hay que abrir un periodo de consultas de hasta 15 días con nosotros, los representantes.',10,'si'],['Necesita nuestra autorización: el comité tiene derecho de veto.',-15,'no']],
 '40.2 ET',22,'El traslado colectivo exige un periodo de consultas previo con los representantes, de duración no superior a 15 días. El comité negocia, pero no tiene veto.')
ng(2,'A','Lo exigen las necesidades de funcionamiento. Muchísimas necesidades. Un funcionamiento tremendo.',[
 ['Entonces enséñenos la documentación que acredita la causa económica, técnica, organizativa o de producción.',10,'si'],['Si usted lo dice, será verdad.',-15,'no'],['Eso lo será su caballo.',-15,'no']],
 '40.1 y 40.2 ET',22,'La empresa debe acreditar las causas y entregar a los representantes la documentación que las justifica durante las consultas.')
ng(3,'A','Muy bien, listillo. Pero el que no quiera irse se queda en la calle y sin un céntimo. Sin. Nada.',[
 ['Entonces nos encadenaremos a la amasadora.',-15,'no'],['Se equivoca: cobraría 45 días por año sin tope.',-15,'no'],['Eso es un farol: quien no quiera trasladarse puede extinguir su contrato con 20 días de salario por año, hasta un máximo de 12 mensualidades.',10,'si']],
 '40.1 ET',23,'La persona afectada puede optar por extinguir su contrato con 20 días de salario por año de servicio, prorrateados por meses, con un máximo de 12 mensualidades.')
ng(4,'A','No hay acuerdo posible. Acabaré las consultas sin acuerdo, decidiré yo y vosotros os aguantaréis para siempre.',[
 ['Si decide sin causa o de mala fe, lo impugnaremos: conflicto colectivo y demandas individuales ante el Juzgado de lo Social.',10,'si'],['Pues llamaré a mi abuela.',-15,'no'],['Pues anularemos nosotros el traslado por mayoría del comité.',-15,'no']],
 '40.2 ET; 138 y 153 LRJS',23,'La decisión empresarial se puede impugnar judicialmente, de forma colectiva e individual. El comité no puede anularla por sí mismo.')
ng(5,'A','Entonces haré un traslado pequeñito. Me llevo solo a los trece del comité. A vosotros. Por casualidad.',[
 ['No puede: los representantes tenemos prioridad de permanencia. Y sería una represalia.',10,'si'],['De acuerdo, siempre quisimos conocer mundo.',-15,'no'],['No puede: un representante no puede ser trasladado jamás, bajo ninguna circunstancia.',-15,'no']],
 '40 y 68.b ET',23,'Los representantes tienen prioridad de permanencia en los traslados. No es inmunidad absoluta, pero no se les puede escoger como diana.','REVISAR: comprobar el apartado concreto del art. 40 en la versión vigente.')
def pr(c,e,ok,exp,art='64 ET',pag=16): mas('negociacion',[[6,'B','',c,e,exp,ok,art,pag,'']])
pr('Conciliación: bolsa de horas y turnos fijos para quien tiene personas a cargo. Dato: el 41 % del absentismo coincide con cambios de turno avisados el mismo día.',15,'si','Propuesta concreta, viable y respaldada con un dato.','34.8 y 64 ET')
pr('Seguridad en los hornos: extracción nueva y pausas térmicas. Dato: 14 quemaduras con baja en 12 meses y 39 ºC en la línea 3.',15,'si','El comité vigila el cumplimiento en prevención y puede exigir medidas con datos de siniestralidad.')
pr('Plus de turnos del 8 %. Dato: cuesta 190.000 € al año, menos de lo que se gastó la empresa en rotación de personal el año pasado.',15,'si','Una petición retributiva acotada y comparada con un coste que la empresa ya soporta es defendible.')
pr('Subida salarial del 60 % y un poni por familia.',-20,'no','Pedir demasiado y sin justificación hunde tu credibilidad. Se negocia de buena fe y con datos.')
pr('Firma o filtramos a la prensa las cuentas reservadas que nos enseñó en las consultas.',-25,'no','Los representantes tienen deber de sigilo sobre la información comunicada como reservada. Además, es una amenaza sin base.','65 ET')
pr('O nos da todo hoy o mañana paramos la fábrica, sin preaviso ni nada.',-20,'no','Amenazar con una huelga sin seguir el procedimiento debilita la negociación: la huelga exige, entre otras cosas, preaviso.','3 RDL 17/1977')
pr('Que el retrato a caballo presida el comedor, pero con Puri a caballo.',-10,'no','Emocionante, pero no es una mejora de condiciones de trabajo.')

esc('c5a',5,'aventura','despacho','folipe@100,178,36 | don_evaristo@254,160,42 | puri@34,160,36 | esceptica@176,176,36','manual@160,124,20','','apr_puri & apr_mari & apr_manual','c5_intro','c5_listo','c5b',
 'Antes del duelo, aprende réplicas: habla con Puri, con Maricarmen y consulta el Manual.','Habla con Puri y con Maricarmen, y usa el Manual que está en la escena.')
D('c5_intro','c5a','don_evaristo','Así que un comité. En MI fábrica. Delante de MI retrato ecuestre. Pasad, pasad. Os voy a destrozar dialécticamente.')
inter('c5a',[
 ['puri','hablar','!apr_puri','c5_puri'],['puri','hablar','apr_puri','c5_puri'],['puri','mirar','','c5_puri_mirar'],
 ['esceptica','hablar','!apr_mari','c5_mari'],['esceptica','hablar','apr_mari','c5_mari'],
 ['manual','mirar','','c5_manual'],['manual','coger','','c5_manual'],['manual','usar','','c5_manual'],
 ['don_evaristo','mirar','','c5_jefe_mirar'],['don_evaristo','hablar','','c5_jefe'],['don_evaristo','dar','','c5_jefe'],
])
D('c5_puri','c5a','puri','Readmitida y con ganas. Apunta: cuando diga «el que no vaya se queda sin nada», es un farol. 20 días por año, máximo 12 mensualidades. Art. 40.',ef='+apr_puri')
D('c5_puri_mirar','c5a','folipe','Puri ha vuelto del juzgado rejuvenecida quince años. Le sienta bien la nulidad.')
D('c5_mari','c5a','esceptica','Cuando diga «necesidades», tú di «papeles». Y antes de cualquier traslado colectivo, periodo de consultas: hasta 15 días, con nosotros delante.',ef='+apr_mari')
D('c5_manual','c5a','folipe','Último repaso. Páginas 22 y 23: el traslado. Mi profe de IPE ha subrayado «prioridad de permanencia» tres veces.',ef='+apr_manual | manual')
D('c5_jefe_mirar','c5a','folipe','Don Evaristo, y detrás, Don Evaristo a caballo sobre una galleta. El caballo parece avergonzado.')
D('c5_jefe','c5a','don_evaristo','Habla con tus amiguitos primero, galletero. Me gusta machacar a gente preparada.')
D('c5_listo','c5a','folipe','Me llamo Folipe. Tú intentaste trasladar a mi plantilla. Prepárate para negociar.')
esc('c5b',5,'duelo','despacho','','','A','','','','c5c','Fase A: tumba el traslado contestando a cada excusa.','Consultas, documentos, 20 días por año, impugnación y prioridad de permanencia. Cada excusa pide una.')
esc('c5c',5,'propuestas','despacho','','','B','','','','','Fase B: elige las 3 mejoras que vas a defender.','Busca las que traen un dato detrás y que se podrían firmar mañana.')
