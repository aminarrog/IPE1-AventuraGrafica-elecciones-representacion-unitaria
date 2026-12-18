mas('interfaz',[
('mini_mesa_titulo','Monta las mesas electorales'),
('mesa_instrucciones','Arrastra a cada persona a su puesto (o tócala y luego toca el puesto) y deja en «Material» solo lo que hace falta. Quien sobre, se queda en el banquillo.'),
('mesa_banquillo','Banquillo'),('mesa_vacio','(puesto vacío)'),
('mesa_pregunta','Mesa electoral: {puesto}'),('mesa_pregunta_objeto','Material de la mesa: {objeto}'),
('mesa_incluir','Se lleva a la mesa'),('mesa_excluir','No se lleva a la mesa'),
('mesa_perfecta','Mesas constituidas sin una sola irregularidad.'),('mesa_con_fallos','Irregularidades en la constitución: {n}. Cada persona mal colocada sube el riesgo de nulidad.'),
('mini_cola_titulo','Ventanilla electoral'),('cola_progreso','{i} de {n}'),
('mini_reparto_titulo','Atribución de puestos'),
('reparto_colegio','Colegio de {colegio}: {puestos} puestos, {votos} votos válidos.'),
('reparto_p_fuera','Paso 1. ¿Qué lista se queda fuera por no llegar al 5 %?'),
('reparto_ninguna','Ninguna: todas llegan al 5 %'),
('reparto_exp_fuera','Se calcula el porcentaje de cada lista sobre los votos de su colegio. Quien no alcanza el 5 % no recibe puestos.'),
('reparto_cociente','Paso 2. Cociente = {votos} votos / {puestos} puestos = {q}'),
('reparto_entera','{lista}: {v} / {q} = {e} puestos enteros, y sobran {r} votos de resto'),
('reparto_sobran','Paso 3. Repartidos {a} puestos por cociente. Quedan {s} por adjudicar a los restos mayores.'),
('reparto_p_puestos','Paso 4. Adjudica tú los puestos definitivos. ¿Cuántos se lleva cada lista?'),
('reparto_pregunta','Reparto en {colegio}: puestos de {lista}'),
('reparto_exp','Cociente {q}. La parte entera de votos/cociente da los primeros puestos y los sobrantes van a los mayores restos.'),
('reparto_articulo','71.2.b ET'),('reparto_pagina_5','13'),('reparto_pagina','14'),
('reparto_final','Resultado: {txt}'),
('mini_resultado_titulo','Resultado de las elecciones'),
('resultado_riesgo','Riesgo de nulidad acumulado: {r} %. Límite: {l} %.'),
('btn_repetir_capitulo','Repetir el capítulo'),('btn_continuar_igual','Seguir la historia igualmente'),
])
hoja('mesa',['id','nombre','tipo','detalle','hueco','explicación','artículo','página','nota_profesor'],[
['m1','Chema Rey','persona','OPERARIOS · 57 años · 30 años en la empresa · no es candidato','op_presi','Preside quien tiene más antigüedad y no es candidato.','73 ET',10],
['m2','Puri Blanco','persona','OPERARIOS · 52 años · 25 años en la empresa · CANDIDATA','','Puri es candidata, y nadie de la mesa puede serlo.','73 ET',10],
['m3','Don Fermín','persona','OPERARIOS · 66 años · 19 años en la empresa · no es candidato','op_mayor','Es el elector de mayor edad: vocal.','73 ET',10],
['m4','Jonathan Vega','persona','OPERARIOS · 17 años · 3 años en la empresa · no es candidato','op_menor','Es el elector de menor edad. A los 17 no puede ser candidato, pero sí es elector: vocal y secretario.','73 ET',10,'REVISAR: el ET atiende a la edad entre los electores; se incluye a un menor de 18 a propósito para distinguir elector de elegible.'],
['m5','Begoña Sanz','persona','TÉCNICOS · 50 años · 36 años en la empresa · CANDIDATA','','Es la más antigua, pero es candidata: le sustituye su suplente.','73 ET',10],
['m6','Amparo Cid','persona','TÉCNICOS · 49 años · 28 años en la empresa · suplente de Begoña · no es candidata','te_presi','Entra como presidenta por ser la suplente de la trabajadora más antigua, que es candidata.','73 ET',10],
['m7','Ramón Oliva','persona','TÉCNICOS · 64 años · 12 años en la empresa · no es candidato','te_mayor','Es el elector de mayor edad de su colegio: vocal.','73 ET',10],
['m8','Lucía Ferrer','persona','TÉCNICOS · 23 años · 2 meses en la empresa · no es candidata','te_menor','Es la electora de menor edad de su colegio: vocal y secretaria.','73 ET',10],
['o1','censo','objeto','Lista de electores','material','Sin censo no se puede comprobar quién vota.','74 y 75 ET',11],
['o2','urna','objeto','Transparente y vacía antes de empezar','material','La urna es imprescindible.','75 ET',11],
['o3','papeletas','objeto','De todas las listas proclamadas, con sus sobres','material','Deben estar disponibles las de todas las candidaturas.','75 ET',11],
['o4','actas','objeto','Para constituir la mesa y recoger el escrutinio','material','La mesa levanta acta.','74 y 75 ET',11],
['o5','cámara oculta de Don Evaristo','objeto','Con su logotipo y un lacito','','Atentaría contra el secreto del voto.','69.1 ET',11],
['o6','papeletas ya rellenadas','objeto','«Para ahorrar tiempo a la plantilla»','','El voto es personal, libre y secreto.','69.1 ET',11],
])
hoja('huecos',['id','nombre'],[['op_presi','Operarios · Presidencia'],['op_mayor','Operarios · Vocal'],['op_menor','Operarios · Vocal y secretaría'],['te_presi','Técnicos · Presidencia'],['te_mayor','Técnicos · Vocal'],['te_menor','Técnicos · Vocal y secretaría'],['material','Material']])
hoja('votaciones',['id','grupo','personaje','situación','opciones','correcta','grave','explicación','artículo','página','nota_profesor'])
def vt(i,p,s,c,g,e,a,pg=11,n=''): mas('votaciones',[[i,'votantes',p,s,'Aceptar | Rechazar',c,g,e,a,pg,n]])
vt('v1','trabajador_generico_1','Buenos días. Aquí mi DNI. Estoy en el censo de operarios, línea 87, y no he votado todavía.','Aceptar','no','Identificado, incluido en el censo y sin votar: adelante.','75 ET')
vt('v2','infiltrado_bigote','Vengo a ejercer mi sagrado derecho. No figuro en el censo, pero mi bigote me avala.','Rechazar','si','Solo vota quien figura en la lista de electores. Admitir su voto es un vicio grave.','69.2 y 75 ET')
vt('v3','trabajador_generico_2','He votado hace diez minutos, pero me he quedado con ganas. ¿Puedo repetir?','Rechazar','si','Cada elector vota una sola vez.','69.1 y 75 ET')
vt('v4','trabajador_generico_4','Soy la interventora de la lista de Borjamari. Aquí mi acreditación. Vengo a estar presente en la votación.','Aceptar','si','Las candidaturas pueden nombrar interventores. Echar a una interventora acreditada es una irregularidad grave.','73.5 ET',11,'REVISAR: comprobar el apartado exacto (73 o 74 ET y RD 1844/1994) sobre interventores y representante de la empresa en la votación')
vt('v5','don_evaristo','Me pondré aquí, detrás de la cabina, asomadito. Solo quiero ver qué vota cada uno. Por cariño.','Rechazar','si','El voto es secreto. La empresa puede designar a alguien que asista a la votación, pero nunca para ver qué vota cada persona.','69.1 y 73.5 ET',11,'REVISAR: comprobar el apartado exacto (73 o 74 ET y RD 1844/1994) sobre interventores y representante de la empresa en la votación')
vt('v6','trabajador_generico_6','Tengo 18 años recién cumplidos, llevo cinco semanas aquí y estoy en el censo. ¿Puedo votar o soy muy nueva?','Aceptar','no','Para votar bastan 16 años y 1 mes de antigüedad.','69.2 ET',6)
vt('v7','trabajador_generico_3','Traigo el voto por correo de Vicente, que está de baja. Bueno, traigo a Vicente en espíritu. Lo voto yo por él.','Rechazar','si','El voto es personal. El voto por correo existe, pero lo emite el propio elector por el procedimiento reglado; no se vota por otro.','69.1 ET; 10 RD 1844/1994')
vt('v8','trabajador_generico_5','Soy la persona que ha designado la empresa para asistir a la votación. Me siento en esa silla, lejos de la cabina, y no abro la boca.','Aceptar','si','La empresa puede designar un representante suyo que asista a la votación y al escrutinio, sin interferir ni ver el sentido del voto.','73.5 ET',11,'REVISAR: comprobar el apartado exacto (73 o 74 ET y RD 1844/1994) sobre interventores y representante de la empresa en la votación')
def pp(i,s,c,g,e,n=''): mas('votaciones',[[i,'papeletas','folipe',s,'Válida | En blanco | Nula',c,g,e,'75 ET',12,n]])
pp('p1','Papeleta oficial de la lista de Folipe, sin ninguna alteración.','Válida','si','Es un voto válido a una lista proclamada.')
pp('p2','Un sobre oficial completamente vacío. Huele a indecisión.','En blanco','no','El sobre sin papeleta es voto en blanco.')
pp('p3','Papeleta de Borjamari con un nombre tachado y «PURI» escrito encima a rotulador.','Nula','si','Las listas son cerradas y bloqueadas: no se tachan ni se añaden nombres.','REVISAR: criterio habitual; hay laudos que salvan marcas irrelevantes.')
pp('p4','En el mismo sobre: una papeleta de Folipe y otra de Borjamari. El votante quería quedar bien.','Nula','si','Solo se puede votar a una lista. Con papeletas de listas distintas no se sabe a quién se vota.')
pp('p5','Papeleta de Borjamari, limpia, aunque el presidente la lee con evidente tristeza.','Válida','si','Es válida. Que no le guste al presidente no la anula.')
pp('p6','En el mismo sobre, dos papeletas idénticas de la lista de Folipe.','Válida','no','Dos papeletas iguales de la misma lista cuentan como un solo voto válido.','REVISAR: criterio tomado por analogía con la legislación electoral general.')
pp('p7','Una receta manuscrita de polvorones. Muy bien explicada. Ninguna lista.','Nula','no','No es una papeleta de ninguna candidatura proclamada.')
hoja('escrutinio',['colegio','puestos','lista','votos','nota_profesor'],[
['operarios',10,'Folipe',118],['operarios',10,'Borjamari',74],['operarios',10,'Galletas Libres',8,'4 % de 200: queda fuera'],
['técnicos y administrativos',3,'Folipe',28,'REVISAR si cambias los votos: el juego calcula el cociente con todos los votos válidos del colegio'],['técnicos y administrativos',3,'Borjamari',32],
])

esc('c3a',3,'retos','sala_electoral','','','r301 | r302','','','','c3b','Calcula cuántas mesas hay que montar.','Página 10: una mesa por colegio y por cada 250 electores o fracción.')
reto('r301',3,'numero','folipe','240 electores en operarios y 72 en técnicos y administrativos. ¿Cuántas mesas electorales montamos en total?','','2','Una mesa por cada colegio de 250 electores o fracción: una para operarios y otra para técnicos.','73 ET',10)
reto('r302',3,'numero','esceptica','No te confíes. Si mañana el colegio de operarios tuviera 260 electores, ¿cuántas mesas necesitaría SOLO ese colegio?','','2','250 electores o fracción: 260 son un tramo de 250 y una fracción de 10, así que dos mesas.','73 ET',10)
esc('c3b',3,'mesa','sala_electoral','','','','','','','c3c','Monta las dos mesas: personas en su sitio y el material justo.','Primero tacha mentalmente a quien sea candidato. Presidencia: más antigüedad. Vocales: mayor y menor edad. El más joven es secretario.')
esc('c3c',3,'cola','sala_electoral','','','votantes','','','','c3d','Abre la votación: decide a quién aceptas y a quién rechazas.','Tres preguntas: ¿está en el censo?, ¿vota por sí mismo y una sola vez?, ¿se respeta el secreto?')
esc('c3d',3,'cola','sala_electoral','','','papeletas','','','','c3e','Escrutinio: clasifica cada papeleta.','Sobre vacío: en blanco. Alterada o de dos listas distintas: nula. Página 12.')
esc('c3e',3,'reparto','sala_electoral','','','','','','','c3f','Aplica la regla del 5 % y reparte los puestos.','Cociente = votos válidos / puestos. Parte entera primero, restos mayores después. Página 14.')
esc('c3f',3,'resultado','sala_electoral','','','victoria_elecciones | fracaso_elecciones','','','','c4a','Comprueba si tus elecciones se sostienen.','Si el medidor de riesgo pasa del límite, puedes repetir el capítulo.')
