# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'el-contador',
 'titulo': 'El Contador',
 'dificultad': 'L',
 'autor': 'Duelo Detective',
 'intro': 'Tres muertes en dos meses: un testigo en una escalera, un fiscal en la ruta, un perito por una '
          'fuga de gas. Antes de cada una llegó una carta firmada «El Contador». Los tres participaron en la '
          'condena de Ernesto Funes, que murió preso. {{La cuarta carta está por llegar|p:trampa}}. Él ya '
          'sabe que estás en el caso, y probablemente esté más cerca de lo que te gustaría.',
 'mundo': 'Ernesto Funes fue condenado hace quince años y murió en prisión. Tres personas ligadas a su '
          "juicio murieron, cada una anunciada por una carta firmada 'El Contador'. La brigada que investiga "
          'trabaja en una comisaría con archivo en el subsuelo. Las muertes fueron el 3, el 19 y el 30 del '
          'mes.',
 'escena': [{'id': 'cartas',
             'nombre': 'Las tres cartas',
             'texto': 'Impresas. Citan frases del juicio. Las tres dicen que Funes declaró haber vuelto {{«a '
                      'las nueve y cuarto»|p:taqui}}. Separan las ideas con una raya doble poco común: '
                      '«—//». Por esos días la periodista {{Vera Lomas|s:vera}} publicó datos que solo tenía '
                      'la brigada.'},
            {'id': 'publica',
             'nombre': 'Sentencia publicada',
             'texto': 'La versión pública del juicio dice que Funes declaró haber vuelto {{«a las nueve y '
                      'cuarenta»|p:taqui}}.'},
            {'id': 'expediente',
             'nombre': 'Expediente en el subsuelo',
             'texto': 'En la planilla de préstamo de la versión taquigráfica original figuran tres nombres: '
                      'Dr. Salas, {{Of. Ríos|s:rios}} y {{A. Weber|s:weber}}, de Archivo.'},
            {'id': 'foto',
             'nombre': 'Foto en el legajo de Funes',
             'texto': 'Funes en una plaza con una nena y, de espaldas, un {{chico de unos diez '
                      'años|p:partida}} que no figura en el expediente.'},
            {'id': 'notas',
             'nombre': 'Margen de documentos viejos',
             'texto': 'Anotaciones de archivo y de sala separadas con «—//». No están firmadas.'}],
 'pericias': [{'id': 'taqui',
               'nombre': 'Versión taquigráfica original',
               'espera': 4,
               'requiere': ['expediente'],
               'texto': 'Dice «a las nueve y cuarto». La versión pública lo transcribió mal. Solo quien leyó '
                        'el original, o estuvo tomando nota en la sala, usaría ese dato.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'trampa',
               'nombre': 'Trampa: datos falsos distintos',
               'espera': 8,
               'requiere': ['cartas', 'expediente'],
               'texto': 'Le diste un testigo inventado distinto a cada uno: a Salas «Olga Brun», {{a '
                        'Ríos|s:rios}} «Pedro Alsina», a Weber nada. La cuarta carta llegó y {{menciona a '
                        '«Pedro Alsina»|p:guardia}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'guardia',
               'nombre': 'Libro de guardia y cámaras del pasillo',
               'espera': 6,
               'requiere': ['trampa'],
               'texto': 'Ríos anotó «Pedro Alsina» en el libro de guardia, que queda abierto en el mostrador '
                        'del archivo. Después de Ríos, la única persona que se detuvo a leerlo {{fue '
                        'Weber|s:weber,p:asistencia}}, al cerrar, durante varios minutos.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'asistencia',
               'nombre': 'Planillas del curso nocturno',
               'espera': 5,
               'texto': 'Weber figura presente las {{tres noches de las muertes|p:peajes}}. La firma es de '
                        'ingreso, a las 19:00; a la salida no se controla. El aula tiene una puerta trasera.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'peajes',
               'nombre': 'Peajes y antenas',
               'espera': 4,
               'texto': 'La noche del choque del fiscal, el teléfono de Julia Funes estaba en otra '
                        'provincia. El de Salas, cerca de la ruta. El de Weber quedó toda la noche en el '
                        'curso, sin moverse un metro.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'partida',
               'nombre': 'Registro civil: hijos de Funes',
               'espera': 9,
               'requiere': ['foto'],
               'texto': 'Además de Julia, Funes reconoció un hijo: Andrés, anotado primero como Funes y '
                        'luego con el apellido de su madre, {{Weber|s:weber}}.',
               'pista': {'escena': [], 'palabras': []}}],
 'sospechosos': [{'id': 'julia',
                  'nombre': 'Julia Funes',
                  'rol': '31 años, hija de Funes',
                  'ficha': 'Juró en televisión que alguien iba a pagar.',
                  'secreto': 'NO mataste a nadie. Estabas en otra provincia la noche del fiscal. Ocultás que '
                             "recibís cartas anónimas que dicen 'yo me ocupo, hermana'. Tenés un medio "
                             'hermano que viste por última vez a los 8 años; se llamaba Andrés y anotaba '
                             'todo en cuadernitos. No sabés dónde está y no querés perjudicarlo.',
                  'actitud': 'Furiosa con la justicia y con la policía. Solo hablás del hermano si demostrás '
                             'que creés en la inocencia de tu padre o te muestran la foto con respeto.',
                  'reacciones': {'foto': 'Te emocionás y tardás en contestar.'},
                  'porque': 'Hija de Funes: juró venganza en televisión.'},
                 {'id': 'salas',
                  'nombre': 'Dr. Emilio Salas',
                  'rol': '62 años, psicólogo forense',
                  'ficha': 'Hizo el perfil que hundió a Funes y ahora perfila al Contador.',
                  'secreto': 'NO sos el asesino. Tu informe sobre Funes fue tendencioso y lo sabés. La noche '
                             'del fiscal fuiste cerca de la ruta a ver a una amante. Pediste el original y '
                             "notaste el error de la sentencia. A vos te dijeron 'Olga Brun' y no se lo "
                             'contaste a nadie. Recordás que el taquígrafo del juicio era un joven muy '
                             'callado; no recordás su cara.',
                  'actitud': 'Soberbio, teoriza sobre el perfil para desviar la atención de sus errores.',
                  'reacciones': {'peajes': 'Muy nervioso: ocultás a tu amante.',
                                 'taqui': 'Admitís haberlo leído y te ponés a la defensiva.'},
                  'porque': 'Perfila al Contador para la brigada.'},
                 {'id': 'rios',
                  'nombre': 'Of. Mariana Ríos',
                  'rol': '36 años, custodia de evidencias',
                  'ficha': 'Tiene acceso a todo y el dato falso que apareció era el suyo.',
                  'secreto': 'NO sos la asesina. Le vendiste información a la periodista Vera Lomas, pero '
                             "nunca el nombre 'Pedro Alsina'. Lo anotaste en el libro de guardia, que queda "
                             'en el mostrador del archivo. Weber es quien cierra; es tan amable y callado '
                             'que nadie lo registra.',
                  'actitud': 'A la defensiva; si la trampa la apunta, entra en pánico y miente sobre haber '
                             'anotado nada. Con trato justo recordás el libro.',
                  'reacciones': {'trampa': 'Pánico total, decís que te quieren incriminar.',
                                 'guardia': 'Aliviada; recordás que Weber se queda leyendo.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Custodia las evidencias.'},
                 {'id': 'vera',
                  'nombre': 'Vera Lomas',
                  'rol': '44 años, periodista',
                  'ficha': 'Publica detalles antes que nadie.',
                  'secreto': "NO sos la asesina. Comprás datos a Ríos y la protegés. Nunca oíste 'Pedro "
                             "Alsina'. Una vez fuiste al archivo y un empleado correctísimo te corrigió de "
                             "memoria: 'Funes dijo nueve y cuarto, no y cuarenta'. No sabés su nombre; usa "
                             'chaleco gris.',
                  'actitud': 'Negociadora: pide algo a cambio de cada dato; cuida su fuente.',
                  'reacciones': {'publica': 'Recordás al empleado si además te preguntan quién conoce el '
                                            'original.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Publica detalles antes que nadie.'},
                 {'id': 'weber',
                  'nombre': 'Andrés Weber',
                  'rol': '35 años, empleado de Archivo',
                  'ficha': 'Ayuda con los expedientes. Estudia de noche.',
                  'secreto': 'SOS EL CONTADOR. Hijo de Funes, fuiste el taquígrafo auxiliar del juicio con '
                             'otro apellido. Firmabas el curso, dejabas el teléfono y salías por atrás. '
                             "Leíste 'Pedro Alsina' en el libro de guardia y lo pusiste en la cuarta carta "
                             'para hundir a Ríos. Versión: estuviste en clase las tres noches y nunca '
                             'conociste a Funes. Le escribís cartas anónimas a Julia.',
                  'actitud': 'Cortés, gris, servicial, respuestas cortas y precisas; ayudás a sospechar de '
                             'Ríos y Salas sin insistir. Jamás te alterás por presión común; solo si hablan '
                             'de Julia o insultan a tu padre. Nunca confesás salvo que junten identidad, '
                             'coartada rota y conocimiento del original.',
                  'reacciones': {'taqui': 'Decís que muchos lo leyeron.',
                                 'asistencia': 'Calma exacta; decís que la planilla es la regla.',
                                 'partida': 'Silencio largo; después hablás de tu padre con voz distinta.',
                                 'notas': 'Decís que esa raya la usa medio archivo.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Trabaja en el Archivo.'}],
 'solucion': {'culpable': 'weber',
              'motivo': 0,
              'motivos': ['Cobrar una por una las culpas de la condena de su padre',
                          'Vender la historia a la prensa',
                          'Tapar un informe pericial falso',
                          'Encubrir una filtración de datos de la brigada'],
              'claves': ['cartas', 'taqui', 'guardia', 'asistencia', 'notas', 'partida'],
              'relato': 'Weber, hijo de Funes, conocía el juicio palabra por palabra. Su coartada era una '
                        'firma de ingreso. Leyó el dato falso en el libro de guardia para que la trampa '
                        'señalara a Ríos, y marcaba las ideas igual en las cartas que en los márgenes.'},
 'chispas': True,
 'menciones': [['rios|mariana', ['s:rios']],
               ['vera|periodista', ['s:vera']],
               ['weber', ['s:weber']],
               ['nueve y cuarto', ['p:taqui']],
               ['alsina|libro de guardia', ['p:guardia']],
               ['curso', ['p:asistencia']],
               ['peajes?|antenas?', ['p:peajes']],
               ['medio hermano|andres', ['p:partida']]]}
