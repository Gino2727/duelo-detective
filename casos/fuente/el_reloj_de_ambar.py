# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'el-reloj-de-ambar',
 'titulo': 'El reloj de ámbar',
 'dificultad': 'media',
 'tema': 'poderes',
 'autor': 'Duelo Detective',
 'intro': 'El ilusionista «Lucius» despertó en su camarín sin recordar la última hora. Su cuaderno de '
          'secretos desapareció. En el piso quedó un reloj de bolsillo de ámbar que hace algo que no debería '
          'ser posible: borra recuerdos. Nadie sabe bajo qué condiciones. Averiguarlo es tu trabajo.',
 'mundo': 'El ilusionista conocido como Lucius perdió la memoria de una hora, entre las 22 y las 23, en su '
          'camarín del Teatro Odeón. Desapareció su cuaderno. Se encontró un reloj de bolsillo antiguo.',
 'laboratorio': {'intro': 'Con voluntarios podés probar el reloj: borra como mucho unos minutos. Cambiá las '
                          'condiciones y mirá qué pasa. La primera fila es lo que se reconstruyó de la noche '
                          'del hecho. Tenés pocos intentos: pensá qué querés averiguar con cada uno.',
                 'factores': [{'id': 'cuerda',
                               'nombre': 'Cuerda',
                               'opciones': ['Recién dada', 'Sin dar cuerda']},
                              {'id': 'nombre',
                               'nombre': 'Lo que dice quien lo usa',
                               'opciones': ['El nombre de nacimiento de la persona', 'Su apodo', 'Nada']},
                              {'id': 'distancia',
                               'nombre': 'Distancia',
                               'opciones': ['A un paso, oye el tic-tac', 'Del otro lado de la sala']},
                              {'id': 'mirada',
                               'nombre': 'Mirada',
                               'opciones': ['Se miran a los ojos', 'De espaldas']},
                              {'id': 'luz', 'nombre': 'Luz', 'opciones': ['Encendida', 'Apagada']}],
                 'intentos': 7,
                 'conocido': [0, 0, 0, 0, 0],
                 'exito': 'Funcionó: no recuerda los últimos minutos.',
                 'fallo': 'No pasó nada: recuerda todo.'},
 'escena': [{'id': 'reloj',
             'nombre': 'El reloj',
             'texto': '{{Tapa de ámbar|m:1}}. Para darle cuerda hace falta una {{llavecita aparte|p:llave}}, '
                      'que no está.'},
            {'id': 'camarin',
             'nombre': 'El camarín',
             'texto': 'La puerta no está forzada: {{Lucius abrió a alguien|p:portero}}. {{Dos sillas|x}} '
                      'enfrentadas, muy juntas.'},
            {'id': 'afiches',
             'nombre': 'Afiches y papeles',
             'texto': 'En todos lados figura {{«Lucius»|p:identidad}}. Ningún papel del teatro dice otro '
                      'nombre.'},
            {'id': 'boleta',
             'nombre': 'Boleta rota en el cesto',
             'texto': 'Comprobante de una {{casa de empeños|p:empenos}}, de hace quince años: un violín a '
                      'nombre de {{«Evaristo Funes»|p:identidad}}.'}],
 'pericias': [{'id': 'medico',
               'nombre': 'Examen médico de Lucius',
               'espera': 0,
               'texto': 'Sin golpes ni sustancias. Falta exactamente la memoria de una hora. En el teatro se '
                        'comenta que {{un mago rival quiere sus trucos|m:0}} y que Lucius {{echó gente hace '
                        'poco|m:3}}.'},
              {'id': 'identidad',
               'nombre': 'Registro civil de Lucius',
               'espera': 3,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Lucius nació como Evaristo Funes. Cambió de nombre hace catorce años y no lo usa. '
                        'Tiene un hermano, {{Ciro|s:ciro}}, con quien {{arrastra deudas|m:2}}.'},
              {'id': 'empenos',
               'nombre': 'Libro de la casa de empeños',
               'espera': 5,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'La casa era del padre de Irma Castell. Las operaciones de ese año están anotadas '
                        'con {{letra de Irma|s:irma}}, incluida la de Evaristo Funes.'},
              {'id': 'llave',
               'nombre': 'Buscar la llave de cuerda',
               'espera': 4,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Una llavecita con restos de ámbar apareció cosida dentro del forro de un estuche de '
                        'lupas de {{Irma Castell|s:irma}}.'},
              {'id': 'portero',
               'nombre': 'Cuaderno del portero',
               'espera': 2,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Entre las 22 y las 23 pasaron a los camarines: Mora, {{Ciro|s:ciro}} e {{Irma '
                        'Castell|s:irma}}.'}],
 'sospechosos': [{'id': 'mora',
                  'nombre': 'Mora',
                  'rol': 'asistente de Lucius',
                  'ficha': 'Conoce todos sus trucos.',
                  'secreto': 'NO fuiste. Solo lo conocés como Lucius. A las 22:05 le llevaste agua y te '
                             'fuiste. Querías irte con otro mago y lo ocultás.',
                  'actitud': 'Nerviosa y leal a medias.',
                  'reacciones': {},
                  'porque': 'Asistente: encontró a Lucius.'},
                 {'id': 'ciro',
                  'nombre': 'Ciro',
                  'rol': 'hermano de Lucius',
                  'ficha': 'Le reclama plata desde hace años.',
                  'secreto': 'NO fuiste. Sabés que su nombre real es Evaristo. Fuiste a pedirle plata, '
                             'discutiste desde la puerta sin entrar y te fuiste 22:15. Él te contó hace años '
                             'que empeñó el violín de su padre en un local de anticuarios.',
                  'actitud': 'Resentido; protegés el nombre real hasta que te tratan con respeto.',
                  'reacciones': {'boleta': 'Te emocionás: era el violín de tu padre.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Es el hermano de Lucius.'},
                 {'id': 'irma',
                  'nombre': 'Irma Castell',
                  'rol': 'anticuaria',
                  'ficha': 'Dice que vino a saludar a «ese tal Lucius», a quien no conocía.',
                  'secreto': 'SOS LA CULPABLE. Reconociste a Lucius como Evaristo, que le empeñó a tu padre '
                             'un violín. El reloj era de tu familia; querés el cuaderno porque él anotó cómo '
                             'funciona el reloj y dónde está su gemelo. Entraste a las 22:20, te sentaste '
                             "cerca, le diste cuerda, dijiste 'Evaristo' y te llevaste el cuaderno. Versión: "
                             'saludaste desde la puerta y nunca lo habías visto.',
                  'actitud': 'Refinada, serena, fingís no creer en relojes mágicos. No confesás sin '
                             'identidad, llave y vínculo.',
                  'reacciones': {'reloj': 'Demasiado desinterés.',
                                 'empenos': 'Perdés la sonrisa.',
                                 'llave': 'Decís que compraste el estuche usado.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Su nombre aparece ligado al caso.'}],
 'solucion': {'culpable': 'irma',
              'motivo': 1,
              'motivos': ['Robar los trucos para otro mago',
                          'Quedarse con el secreto de los relojes',
                          'Cobrar una deuda entre hermanos',
                          'Vengar un despido'],
              'claves': ['identidad', 'empenos', 'llave', 'portero'],
              'regla': [0, 0, 0, -1, -1],
              'relato': 'El reloj solo borra con cuerda recién dada, a un paso y si quien lo usa pronuncia '
                        'el nombre de nacimiento. La mirada y la luz no importan. Irma conocía a Evaristo '
                        'por el empeño, tenía la llave y estuvo en el camarín.'},
 'chispas': True,
 'menciones': [['ciro|hermano', ['s:ciro']],
               ['irma|castell|anticuaria', ['s:irma']],
               ['empen\\w+|violin|anticuarios?', ['p:empenos']],
               ['evaristo|nombre real', ['p:identidad']],
               ['llave\\w*', ['p:llave']],
               ['portero', ['p:portero']]]}
