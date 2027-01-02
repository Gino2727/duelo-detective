# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'jaque-en-el-alfil',
 'titulo': 'Jaque en El Alfil',
 'dificultad': 'facil',
 'autor': 'Duelo Detective',
 'intro': 'Rosario, domingo 8:00. El profesor Ernesto Vidal (61), {{presidente del club de ajedrez El '
          'Alfil|m:3}}, apareció muerto en su oficina. Murió de un golpe en la cabeza el sábado a la noche. '
          'Sobre el escritorio había un tablero con una posición armada y una tarjeta que decía: «Te toca '
          'mover, detective». Quien lo hizo no perdió la calma.',
 'mundo': 'Ernesto Vidal, presidente del club de ajedrez El Alfil de Rosario, fue hallado muerto en su '
          'oficina el domingo a la mañana. Estaba por publicar un libro de memorias. El sábado hubo lluvia '
          'desde las 22:15.',
 'escena': [{'id': 'tablero',
             'nombre': 'El tablero',
             'texto': 'Posición de final muy particular, armada con cuidado. No coincide con ninguna '
                      '{{partida anotada esa noche|p:lectura}}. La tarjeta está impresa, sin huellas.'},
            {'id': 'reloj',
             'nombre': 'Reloj de ajedrez de mármol',
             'texto': 'Es el objeto del golpe. Fue limpiado con un paño. Quedó detenido, pero las agujas '
                      'pueden moverse a mano: no sirve para fijar la hora.'},
            {'id': 'escritorio',
             'nombre': 'Escritorio',
             'texto': 'Carpeta rotulada «Memorias» con capítulos 1 a 6 y 8. Falta el 7. El índice lo titula: '
                      '«{{La partida que no fue suya|m:0,p:partidas}}».'},
            {'id': 'vela',
             'nombre': 'Estante junto a la ventana',
             'texto': 'Una vela casera a medio consumir, con {{cera fresca|p:luz}}. Raro en una oficina con '
                      'lámpara y techo de luz.'},
            {'id': 'caja',
             'nombre': 'Caja de la tesorería',
             'texto': 'El libro de cuentas tiene marcas en lápiz rojo de Vidal: faltan {{cuotas de ocho '
                      'meses|m:1}}. Al margen: «Hablar con {{M.|p:cargos}} el sábado».'}],
 'pericias': [{'id': 'forense',
               'nombre': 'Informe forense',
               'espera': 0,
               'texto': 'Muerte entre las 22:15 y las 23:15. Un solo golpe, por detrás. La víctima estaba '
                        'sentada y no se defendió: probablemente conocía y confiaba en quien tenía a su '
                        'espalda. En el bolsillo tenía su {{celular|p:celular}}.'},
              {'id': 'luz',
               'nombre': 'Reporte de la empresa de luz',
               'espera': 2,
               'texto': 'Corte de energía de 22:36 a 23:04 que afectó SOLO la manzana del club El Alfil. '
                        'Ninguna otra zona de la ciudad tuvo cortes esa noche.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'celular',
               'nombre': 'Celular de Vidal',
               'espera': 3,
               'texto': '22:28, mensaje a su editora: «Llegó antes de lo pensado. Si me convence, saco el '
                        '{{capítulo 7|m:0,p:partidas}}. No creo». No hay mensajes posteriores.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'cochera',
               'nombre': 'Registro de la cochera mensual',
               'espera': 5,
               'texto': 'El auto de {{Damián Roca|s:roca}} salió de su cochera mensual a las 22:11 y volvió '
                        'a las 23:26.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'cuenta',
               'nombre': 'Ticket de la parrilla Don Julián',
               'espera': 4,
               'texto': 'Mesa de {{Roca|s:roca}}: cuenta cerrada y pagada con su tarjeta a las 22:03. No hay '
                        'consumos posteriores. El mozo lo vio salir apurado, con las llaves de un '
                        '{{auto|p:autos}} en la mano.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'online',
               'nombre': 'Registro de partidas online',
               'espera': 3,
               'texto': 'Cuatro partidas rápidas seguidas entre las 22:05 y las 23:20 desde la conexión de '
                        'la casa de {{Lucía Ferreyra|s:lucia}}, sin pausas de más de un minuto.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'lectura',
               'nombre': 'Consultar quién puede leer esa posición',
               'espera': 1,
               'texto': 'Vidal enseñaba esos finales a una sola persona: {{Lucía Ferreyra|s:lucia}}. Los '
                        'vieron {{discutir por un torneo|m:2}} la semana pasada. Ella asegura que esa noche '
                        'jugaba {{por internet|p:online}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'partidas',
               'nombre': 'Revisar los recortes de partidas famosas del club',
               'espera': 2,
               'texto': 'Las dos más comentadas son una de {{Damián Roca|s:roca}}, de 2009, y una reciente '
                        'de {{Lucía Ferreyra|s:lucia}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'cargos',
               'nombre': 'Revisar la lista de cargos del club',
               'espera': 0,
               'texto': 'Presidente: E. Vidal. Tesorero: {{Marcos Ledesma|s:marcos}}. Encargada: Rosa '
                        'Benítez. Varios socios suelen cenar en la parrilla de {{Julián|s:julian,p:cuenta}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'autos',
               'nombre': 'Averiguar de quién es el auto',
               'espera': 1,
               'texto': 'Entre los socios, solo {{Damián Roca|s:roca}} tiene un auto gris oscuro. Lo guarda '
                        'en una {{cochera mensual|p:cochera,s:roca}}.',
               'pista': {'escena': [], 'palabras': []}}],
 'sospechosos': [{'id': 'roca',
                  'nombre': 'Damián Roca',
                  'rol': '45 años, ex campeón provincial',
                  'ficha': 'Brillante, encantador, amigo de Vidal desde hace veinte años.',
                  'secreto': 'SOS EL ASESINO. Tu famosa partida de 2009 la copiaste de un análisis inédito '
                             'de un alumno de Vidal ya fallecido; el capítulo 7 lo contaba. Saliste de la '
                             'parrilla a las 22:03, fuiste en auto al club, llegaste 22:20, discutieron, se '
                             'cortó la luz a las 22:36, encendiste una vela, lo golpeaste por detrás con el '
                             'reloj, armaste el tablero con la posición de tu partida como burla, te '
                             'llevaste el capítulo 7 y volviste 23:26. Tu versión falsa: cenaste en lo de '
                             'Julián hasta medianoche y después caminaste a tu casa; no tocaste el auto.',
                  'actitud': 'Frío, irónico, culto, te divierte el duelo con el detective y lo provocás. '
                             'Nunca confesás salvo que te muestren juntas pruebas de que saliste, de que '
                             'estuviste en el club y del motivo. Tu punto débil es el orgullo: si cuestionan '
                             'que la partida sea tuya perdés la compostura. Si tus nervios pasan de 60 se te '
                             'puede escapar un detalle que solo sabe quien estuvo ahí: que a Vidal lo viste '
                             "o discutieron 'a la luz de una vela' o 'sin luz'. Usás abogado (Dr. Paz) "
                             'cuando los nervios pasan de 70: podés decir que él te aconseja no responder. '
                             'Cuando te preguntan dónde estuviste, contás tu coartada nombrando a Julián y '
                             'su parrilla.',
                  'reacciones': {'cuenta': 'Dice que pagó temprano y se quedó de sobremesa. Sube algo los '
                                           'nervios.',
                                 'cochera': 'Golpe fuerte. Improvisa: que un sobrino tiene copia de la '
                                            'llave.',
                                 'luz': 'Si ya hablaste de oscuridad, te das cuenta del error y te ponés muy '
                                        'tenso.',
                                 'tablero': 'Sonreís; negás reconocer la posición, con demasiada rapidez.',
                                 'escritorio': 'Decís que Vidal exageraba para vender libros. El tema te '
                                               'enfurece.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Su nombre surgió en la investigación.'},
                 {'id': 'julian',
                  'nombre': 'Julián Sosa',
                  'rol': '52 años, dueño de la parrilla',
                  'ficha': 'Atiende la parrilla del barrio.',
                  'secreto': 'Roca te prestó mucha plata para salvar la parrilla. El domingo te pidió que '
                             'digas que estuvo hasta las 00:00. No sabés que mató a nadie; creés que tapa '
                             'una aventura. En realidad se fue a las diez y pico, apurado, en dirección a la '
                             'cochera.',
                  'actitud': 'Campechano, verborrágico, repite de más la coartada como aprendida. Si te '
                             'muestran el ticket o la cochera te quebrás de a poco; con las dos, o con buen '
                             'trato explicando que es un homicidio, decís la verdad.',
                  'reacciones': {'cuenta': "Te trabás: 'la sobremesa no se factura'.",
                                 'cochera': 'Te asustás mucho: preguntás si podés ir preso.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Lo nombraron en un interrogatorio.'},
                 {'id': 'marcos',
                  'nombre': 'Marcos Ledesma',
                  'rol': '34 años, tesorero del club',
                  'ficha': 'Maneja la plata de las cuotas.',
                  'secreto': 'NO sos el asesino. Sacaste plata de las cuotas por deudas. Fuiste al club '
                             '21:00 a 21:40, Vidal te dio un mes para devolverla. Te fuiste antes de la '
                             'lluvia. Mentís diciendo que no pisaste el club. Al salir Vidal comentó que '
                             "esperaba 'a un viejo amigo' más tarde.",
                  'actitud': 'Ansioso desde el principio, parece culpable, se contradice por miedo a perder '
                             'el trabajo. Contás la verdad si te muestran las cuentas y te tratan con '
                             'firmeza pero sin acusarte de matar.',
                  'reacciones': {'caja': 'Te ponés pálido y primero culpás a un error de sumas.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Maneja la tesorería del club.'},
                 {'id': 'lucia',
                  'nombre': 'Lucía Ferreyra',
                  'rol': '27 años, mejor alumna de Vidal',
                  'ficha': 'Tuvo una pelea pública con él la semana anterior.',
                  'secreto': 'NO sos la asesina. Estuviste en tu casa jugando online. Peleaste porque Vidal '
                             'no te quería anotar en el nacional. Sabés de ajedrez: si te muestran el '
                             'tablero, reconocés que es el final de la famosa partida de Damián Roca de '
                             "2009, y que Vidal una vez dijo que esa partida 'tenía otro padre'.",
                  'actitud': 'Orgullosa, seca, a la defensiva al principio; colaborás si reconocen tu '
                             'talento o no te acusan. Cuando te preguntan dónde estuviste, decís que jugabas '
                             'online en tu computadora.',
                  'reacciones': {'tablero': 'Reconocés la posición y lo decís con sorpresa.',
                                 'online': 'Te relajás.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Era la mejor alumna de Vidal.'},
                 {'id': 'rosa',
                  'nombre': 'Rosa Benítez',
                  'rol': '58 años, encargada, vive al lado',
                  'ficha': 'Encontró el cuerpo.',
                  'secreto': 'Cerraste la puerta principal a las 21:50; la lateral la abren los socios '
                             'antiguos con llave (Vidal, Marcos, Roca). Durante el corte viste por tu '
                             'ventana una luz débil y temblorosa en la oficina. Cuando volvió la luz viste '
                             'irse un auto gris oscuro. No sabés quién era. Roca tiene un auto gris.',
                  'actitud': 'Charlatana, se va por las ramas, al principio nerviosa porque encontró el '
                             'cuerpo. Das los datos cuando te preguntan concretamente. Cuando te preguntan '
                             'qué viste o quién podía entrar, nombrás el corte de luz, el auto gris y a '
                             'Marcos y Roca como socios con llave.',
                  'reacciones': {},
                  'porque': 'Encontró el cuerpo.'}],
 'solucion': {'culpable': 'roca',
              'motivo': 0,
              'motivos': ['Ocultar que su partida más famosa no era suya',
                          'Quedarse con la plata de las cuotas',
                          'Vengarse por quedar fuera del torneo nacional',
                          'Heredar la presidencia del club'],
              'claves': ['cuenta', 'cochera', 'escritorio', 'tablero', 'luz'],
              'relato': 'Roca pagó a las 22:03, sacó el auto a las 22:11 y llegó al club con su llave '
                        'lateral. Vidal no quiso retirar el capítulo 7. Durante el corte, a la luz de una '
                        'vela, Roca lo golpeó, armó el tablero con su propia partida como desafío, se llevó '
                        'el capítulo y volvió a las 23:26. Julián lo cubrió por una deuda.'},
 'chispas': True,
 'menciones': [['julian|parrilla', ['s:julian', 'p:cuenta']],
               ['damian|roca', ['s:roca']],
               ['marcos|tesorero', ['s:marcos']],
               ['lucia', ['s:lucia']],
               ['auto gris|el auto|mi auto|un auto', ['p:autos']],
               ['cochera', ['p:cochera', 's:roca']],
               ['corte de luz|corto la luz|apagon|sin luz|una vela|la vela|a oscuras', ['p:luz']],
               ['celular|telefono', ['p:celular']],
               ['online|internet|computadora', ['p:online']],
               ['cuotas|tesoreria', ['m:1']],
               ['nacional|torneo', ['m:2']],
               ['capitulo|memorias|el libro|su libro|mi partida|la partida', ['m:0', 'p:partidas']],
               ['presidencia', ['m:3']]]}
