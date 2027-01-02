# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'nieve-sobre-el-lago',
 'titulo': 'Nieve sobre el lago',
 'dificultad': 'dificil',
 'autor': 'Duelo Detective',
 'intro': 'Bariloche, martes. {{Una nevada|p:nieve}} dejó aislada la hostería. El doctor Hugo Lanari (64), '
          'psiquiatra, apareció muerto en su estudio, cerrado por dentro. Varios huéspedes juran haber '
          '{{escuchado su voz a las 23:00|p:audio}}. Todos tienen algo que callar, y el que mejor coartada '
          'tiene no siempre es el que dice la verdad.',
 'mundo': 'El psiquiatra Hugo Lanari murió el lunes a la noche en su estudio de una hostería aislada por la '
          'nieve. Se cenó a las 20:30 y Lanari se retiró a las 21:00. A las 23:00 se oyó su voz dictando '
          'detrás de la puerta. Estaba escribiendo un libro sobre casos antiguos.',
 'escena': [{'id': 'estudio',
             'nombre': 'El estudio',
             'texto': 'Golpe en la nuca. La puerta tiene un {{pestillo|x}} que se traba solo al cerrarse '
                      'desde afuera. La estufa estaba al máximo; la habitación, {{sofocante|p:digestion}}.'},
            {'id': 'escritorio',
             'nombre': 'Escritorio',
             'texto': 'Un parlante inteligente, un grabador digital y un manuscrito abierto en {{«Caso T.: '
                      'el chico del muelle»|m:1}}. Las páginas siguientes fueron arrancadas.'},
            {'id': 'ventana',
             'nombre': 'Ventana y jardín',
             'texto': 'Ventana cerrada. La nieve alrededor no tiene {{una sola huella|x}}.'},
            {'id': 'chimenea',
             'nombre': 'Chimenea del salón',
             'texto': 'Restos de hojas quemadas. Se lee un {{sello de clínica|p:ficha}} y el nombre «Tomás '
                      'M...». Entre las cenizas queda también una {{factura impaga de la hostería|m:2}}.'},
            {'id': 'cajon',
             'nombre': 'Cajón forzado',
             'texto': 'El cajón donde Lanari guardaba documentos está forzado. {{Falta un testamento|m:0}} '
                      'que él mismo mencionó en la cena. El testamento anterior nombraba a su ex, {{Paula '
                      'Sáenz|s:paula}}; hay quien habla de {{celos|m:3}}.'}],
 'pericias': [{'id': 'forense',
               'nombre': 'Autopsia preliminar',
               'espera': 0,
               'texto': 'Por la temperatura del cuerpo, muerte entre las 21:00 y las 23:30. La estufa al '
                        'máximo vuelve poco confiable ese cálculo. La cena la sirvió el cocinero, {{Tomás '
                        'Bianchi|s:tomas}}.'},
              {'id': 'digestion',
               'nombre': 'Análisis del contenido gástrico',
               'espera': 6,
               'requiere': ['forense'],
               'texto': 'La cena de las 20:30 casi no había empezado a digerirse. Murió no más de una hora '
                        'después de comer: antes de las 21:30.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'audio',
               'nombre': 'Transcripción de lo que se oyó a las 23:00',
               'espera': 2,
               'texto': 'Testigos recuerdan la frase: «Anoto que {{todavía no cae un solo copo|p:parlante}}, '
                        'así que mañana podré irme temprano». El que pidió silencio para escucharla fue un '
                        'huésped, {{Martín Quiroga|s:martin}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'nieve',
               'nombre': 'Parte meteorológico',
               'espera': 2,
               'texto': 'La nevada empezó a las 21:40 y a las 23:00 era intensa. El estudio tiene ventana '
                        'sin cortina.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'parlante',
               'nombre': 'Historial del parlante',
               'espera': 6,
               'requiere': ['escritorio', 'audio'],
               'texto': 'A las 21:18 se programó desde el propio aparato, por voz no identificada, la '
                        'reproducción de un dictado antiguo a las 23:00.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'ficha',
               'nombre': 'Archivo de la antigua clínica',
               'espera': 8,
               'requiere': ['chimenea'],
               'texto': 'Paciente Tomás Medina, 16 años, tratado tras la muerte de un compañero en un '
                        'muelle. Lanari anotó sospechas de que no fue accidente. Años después el paciente '
                        'cambió su apellido por el materno: {{Quiroga|s:martin}}.',
               'pista': {'escena': [], 'palabras': []}}],
 'sospechosos': [{'id': 'paula',
                  'nombre': 'Paula Sáenz',
                  'rol': '50 años, ex esposa de Lanari',
                  'ficha': 'Llegó sin invitación a discutir por dinero.',
                  'secreto': 'NO lo mataste. A las 22:00 entraste al estudio (la puerta estaba sin trabar), '
                             'lo encontraste ya muerto, forzaste el cajón, te llevaste el testamento que te '
                             'perjudicaba y cerraste; el pestillo trabó solo. Por eso sabés que la voz de '
                             'las 23:00 no podía ser real, y estás aterrada. A las 23:00 estabas en tu '
                             'cuarto.',
                  'actitud': 'Altiva, cortante. Solo contás que ya estaba muerto si te convencen de que no '
                             'vas a cargar con el homicidio o te acorralan con el cajón y la digestión.',
                  'reacciones': {'cajon': 'Te tensás muchísimo.',
                                 'digestion': 'Dudás; estás a punto de decir lo que viste.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'El testamento la afectaba.'},
                 {'id': 'susana',
                  'nombre': 'Susana Ortiz',
                  'rol': '61 años, dueña de la hostería',
                  'ficha': 'Lanari amenazaba con no pagar su larga estadía.',
                  'secreto': 'NO lo mataste. La hostería está quebrada y lo ocultás. Jugaste a las cartas en '
                             'el salón desde las 22:00 con Martín y Tomás el cocinero. Martín propuso el '
                             'juego, insistió en quedarse cerca del pasillo y a las 23:00 pidió silencio: '
                             "'escuchen, Hugo sigue trabajando'. A las 21:10 Martín no estaba en el salón.",
                  'actitud': 'Maternal, charlatana, defiende a Martín, que es encantador.',
                  'reacciones': {},
                  'porque': 'Dueña de la hostería, dio el aviso.'},
                 {'id': 'martin',
                  'nombre': 'Martín Quiroga',
                  'rol': '34 años, médico, admirador de Lanari',
                  'ficha': 'Jugaba a las cartas cuando se oyó la voz.',
                  'secreto': 'SOS EL ASESINO. De chico fuiste Tomás Medina, paciente de Lanari; el libro te '
                             'iba a exponer. A las 21:10 entraste al estudio, lo golpeaste, subiste la '
                             'estufa, programaste a las 21:18 el parlante con un dictado viejo, arrancaste '
                             'las páginas, saliste trabando el pestillo y quemaste las hojas. A las 22:00 '
                             'armaste las cartas para tener testigos. No sabés que Paula entró. Tu versión: '
                             'te fuiste a tu cuarto a leer de 21:00 a 22:00.',
                  'actitud': 'Sereno, amable, lógico. Ayudás al detective y sugerís con sutileza mirar a '
                             'Paula y Susana. Usás tu saber médico para defender el horario de las 23:00. '
                             'Nunca confesás salvo pruebas juntas de hora, grabación e identidad. Si lo '
                             'llaman Tomás perdés la calma.',
                  'reacciones': {'digestion': 'Discutís la precisión del método, demasiado informado.',
                                 'parlante': 'Sugerís que Lanari lo programaba.',
                                 'ficha': 'Larga pausa, voz helada.',
                                 'nieve': 'Decís que un viejo se distrae.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Es uno de los huéspedes.'},
                 {'id': 'tomas',
                  'nombre': 'Tomás Bianchi',
                  'rol': '28 años, cocinero',
                  'ficha': 'Se llama Tomás y esquiva preguntas.',
                  'secreto': 'NO lo mataste y no tenés nada que ver con el paciente del muelle. Robás '
                             'mercadería de la despensa. Serviste la cena 20:30. A las 21:15 viste luz bajo '
                             'la puerta del estudio y a alguien hablar en voz muy baja; creés que era una '
                             'voz de hombre joven. A las 22:00 te sumaste a las cartas.',
                  'actitud': 'Nervioso, desconfiado, teme que lo culpen por llamarse Tomás.',
                  'reacciones': {'chimenea': 'Te asustás por el nombre y jurás que no sos vos.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Trabaja en la hostería.'}],
 'solucion': {'culpable': 'martin',
              'motivo': 1,
              'motivos': ['Cobrar la herencia del testamento',
                          'Impedir que el libro revelara quién fue de adolescente',
                          'Evitar que un huésped moroso hundiera la hostería',
                          'Celos por una antigua relación'],
              'claves': ['digestion', 'audio', 'nieve', 'parlante', 'ficha'],
              'relato': 'Lanari murió antes de las 21:30. La voz de las 23:00 decía que no nevaba, con nieve '
                        'intensa: era una grabación programada a las 21:18. La coartada de las cartas no '
                        'vale nada. El archivo muestra que Martín Quiroga era Tomás Medina.'},
 'chispas': True,
 'menciones': [['paula|ex esposa', ['s:paula']],
               ['martin|quiroga', ['s:martin']],
               ['tomas|cocinero', ['s:tomas']],
               ['nevada|nieve|nevar', ['p:nieve']],
               ['cena|comimos|comio', ['p:digestion']],
               ['voz', ['p:audio']],
               ['muelle|clinica', ['p:ficha']],
               ['libro|manuscrito', ['m:1']]]}
