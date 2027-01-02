# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'vendimia-amarga',
 'titulo': 'Vendimia amarga',
 'dificultad': 'extrema',
 'autor': 'Duelo Detective',
 'intro': 'Mendoza, época de vendimia. Ignacio Ferrer (47), enólogo y dueño de la bodega, apareció asfixiado '
          'en la sala de fermentación. Parece un accidente por acumulación de gas. Los registros '
          'electrónicos ya señalan a alguien con nombre y apellido. Demasiado rápido.',
 'mundo': 'Ignacio Ferrer murió el jueves a la noche en la sala de fermentación de su bodega. A las 21:00 '
          'hubo una cena de cosecha; después cada uno se fue por su lado. Las puertas se abren con tarjetas '
          'personales.',
 'escena': [{'id': 'sala',
             'nombre': 'Sala de fermentación',
             'texto': 'El portón se {{trabó desde afuera|p:accesos}} con una cuña de madera. Un {{pañuelo '
                      'con perfume de mujer|p:perfume}} quedó cerca de la entrada.'},
            {'id': 'tablero',
             'nombre': 'Tablero de ventilación',
             'texto': 'La extracción fue apagada a mano con la clave de mantenimiento, anotada en una '
                      'libreta que hay en administración.'},
            {'id': 'oficina',
             'nombre': 'Administración',
             'texto': 'Una {{campera de hombre|p:campera}} colgada en el perchero. Libreta de claves a la '
                      'vista. Libros de ventas prolijos.'},
            {'id': 'laboratorio',
             'nombre': 'Escritorio del laboratorio',
             'texto': '{{Remito de muestras|p:analisis}} enviadas por Ignacio a un laboratorio externo, con '
                      'la nota: «Si da lo que creo, {{el viernes denuncio|m:2}}».'},
            {'id': 'playa',
             'nombre': 'Playa de estacionamiento',
             'texto': 'Huellas de la camioneta del {{vecino Duarte|s:duarte}} junto al {{alambrado|m:3}}.'}],
 'pericias': [{'id': 'forense',
               'nombre': 'Autopsia',
               'espera': 0,
               'texto': 'Asfixia por dióxido de carbono. Golpe leve previo. Muerte entre las 22:00 y las '
                        '22:45. Con él trabajaban su hermano y socio, {{Matías|s:matias}}, y el capataz, '
                        '{{Ramiro|s:ramiro}}.'},
              {'id': 'accesos',
               'nombre': 'Registro de tarjetas',
               'espera': 3,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'La tarjeta de {{Matías Ferrer|s:matias}} abrió la sala a las 22:04. La de Ignacio, '
                        'a las 22:01. Ninguna otra. Dicen que Matías viene {{perdiendo plata en el '
                        'juego|m:0}}.'},
              {'id': 'campera',
               'nombre': 'Cámara del pasillo de administración',
               'espera': 6,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Matías dejó la campera a las 20:40 y se fue en mangas de camisa. No volvió a '
                        'buscarla. La cámara no apunta a la puerta de la oficina contable. Esa es la oficina '
                        'de {{Silvia Ochoa|s:silvia}}, la contadora, que dice haber pasado esa noche en una '
                        '{{videollamada|p:llamada}}.'},
              {'id': 'llamada',
               'nombre': 'Videollamada con el importador',
               'espera': 5,
               'pista': {'escena': [], 'palabras': []},
               'texto': '{{Silvia Ochoa|s:silvia}} estuvo en videollamada de 21:45 a 22:40. Entre las 22:02 '
                        'y las 22:11 apagó cámara y micrófono «por {{mala señal|p:wifi}}».'},
              {'id': 'wifi',
               'nombre': 'Registro de antenas wifi de la bodega',
               'espera': 8,
               'requiere': ['llamada'],
               'pista': {'escena': [], 'palabras': []},
               'texto': 'El teléfono de Silvia pasó de la antena de administración a la de la sala de '
                        'fermentación entre las 22:03 y las 22:10, y volvió. La señal allí es peor que en su '
                        'oficina.'},
              {'id': 'analisis',
               'nombre': 'Resultado del laboratorio',
               'espera': 7,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'El vino rotulado como reserva de exportación está cortado con vino común y '
                        '{{aditivos no declarados|p:ventas}}.'},
              {'id': 'ventas',
               'nombre': 'Auditoría de ventas',
               'espera': 7,
               'requiere': ['analisis'],
               'texto': 'La diferencia de precio de los lotes adulterados fue a una cuenta de una sociedad a '
                        'nombre de la madre de {{Silvia Ochoa|s:silvia}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'perfume',
               'nombre': 'Cotejo del pañuelo',
               'espera': 3,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Es de Carolina, {{la viuda|m:1}}. Tiene restos de mosto seco de varias horas.'}],
 'sospechosos': [{'id': 'matias',
                  'nombre': 'Matías Ferrer',
                  'rol': '42 años, hermano y socio',
                  'ficha': 'Discutió a los gritos con Ignacio en la cena.',
                  'secreto': 'NO lo mataste. Perdiste plata apostando y le pediste un adelanto; por eso la '
                             'pelea. A las 20:40 dejaste la campera con la tarjeta en administración y te '
                             'fuiste a un casino en el auto de un amigo; mentís diciendo que dormías para '
                             'que no se sepa. Silvia tenía la oficina al lado.',
                  'actitud': 'Impulsivo, agresivo, se contradice.',
                  'reacciones': {'accesos': 'Entrás en pánico: no sabés cómo se usó tu tarjeta.',
                                 'campera': 'Admitís el casino.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Es hermano y socio de la víctima.'},
                 {'id': 'carolina',
                  'nombre': 'Carolina Ibáñez',
                  'rol': '39 años, viuda',
                  'ficha': 'El pañuelo parece suyo.',
                  'secreto': 'NO lo mataste. Tenés una relación con Ramiro, el capataz, y estuviste con él '
                             'en su casa de 21:45 a 23:00. El pañuelo se te cayó a las 18:00. Ignacio te '
                             'contó que sospechaba que alguien de confianza le estaba robando con el vino.',
                  'actitud': 'Fría para que no se note la culpa por el engaño.',
                  'reacciones': {'perfume': 'Explicás que fue a la tarde.'},
                  'porque': 'Viuda de la víctima.'},
                 {'id': 'ramiro',
                  'nombre': 'Ramiro Salas',
                  'rol': '45 años, capataz',
                  'ficha': 'Sabe manejar la ventilación.',
                  'secreto': 'NO lo mataste. Estuviste con Carolina de 21:45 a 23:00 y la cubrís diciendo '
                             'que recorrías las viñas solo. Sabés que la clave está en la libreta de '
                             'administración y que Silvia a veces pedía que rotularan tanques sin explicar.',
                  'actitud': 'Parco, leal, desconfiado de la policía.',
                  'reacciones': {},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Alguien sabe manejar la ventilación.'},
                 {'id': 'silvia',
                  'nombre': 'Silvia Ochoa',
                  'rol': '51 años, contadora',
                  'ficha': 'Estuvo en una videollamada de negocios.',
                  'secreto': 'SOS LA ASESINA. Adulterabas lotes y cobrabas la diferencia; Ignacio envió '
                             'muestras e iba a denunciar. Lo citaste en la sala a las 22:00, tomaste la '
                             'tarjeta de la campera de Matías, apagaste cámara y micrófono, fuiste con el '
                             'teléfono en el bolsillo, lo golpeaste, apagaste la extracción, trabaste el '
                             'portón y volviste. Versión: no te moviste del escritorio, se cortó la señal.',
                  'actitud': 'Precisa, servicial, ofrecés registros que incriminan a Matías, lamentás sus '
                             'deudas. Nunca confesás salvo que junten recorrido, tarjeta disponible y '
                             'fraude.',
                  'reacciones': {'llamada': 'La señal de la zona es pésima, explicás con demasiado detalle.',
                                 'wifi': 'Decís que las antenas se confunden; perdés fluidez.',
                                 'analisis': 'Culpás al capataz.',
                                 'ventas': 'Silencio y pedís un abogado.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Lleva los libros de administración.'},
                 {'id': 'duarte',
                  'nombre': 'Néstor Duarte',
                  'rol': '63 años, bodeguero vecino',
                  'ficha': 'Amenazó a Ignacio por un conflicto de agua.',
                  'secreto': 'NO lo mataste. A las 22:05 estabas en el alambrado cortándole el riego en '
                             'secreto. Viste cruzar el patio hacia la sala a alguien de estatura baja con '
                             'una luz de teléfono en el bolsillo; Matías es muy alto. Callás para no admitir '
                             'lo del agua.',
                  'actitud': 'Gruñón, desafiante. Contás lo que viste si te garantizan que el agua no es el '
                             'tema.',
                  'reacciones': {'playa': 'Te ves obligado a admitir que estuviste.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Sus huellas junto al alambrado.'}],
 'solucion': {'culpable': 'silvia',
              'motivo': 2,
              'motivos': ['Cobrar deudas de juego',
                          'Quedar libre para otra pareja',
                          'Frenar la denuncia de un fraude con el vino',
                          'Ganar el conflicto por el agua'],
              'claves': ['campera', 'llamada', 'wifi', 'analisis', 'ventas', 'tablero'],
              'relato': 'La tarjeta de Matías quedó al alcance en administración. Silvia apagó la cámara '
                        'nueve minutos, fue hasta la sala con el teléfono encima y apagó la extracción con '
                        'la clave de la libreta. Ignacio iba a denunciar su fraude.'},
 'chispas': True,
 'menciones': [['matias|hermano', ['s:matias']],
               ['ramiro|capataz', ['s:ramiro']],
               ['silvia|contadora', ['s:silvia']],
               ['duarte|vecino', ['s:duarte']],
               ['campera|tarjeta', ['p:campera', 'p:accesos']],
               ['videollamada', ['p:llamada']],
               ['laboratorio|muestras', ['p:analisis']],
               ['casino|apuestas|jugando', ['m:0']],
               ['riego|el agua', ['m:3']]]}
