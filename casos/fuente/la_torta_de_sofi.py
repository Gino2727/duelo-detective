# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'la-torta-de-sofi',
 'titulo': 'La torta de Sofi',
 'dificultad': 'bebe',
 'autor': 'Duelo Detective',
 'intro': '{{Cumpleaños de Sofi|m:3}}. A las 16:00 la torta de chocolate con crema estaba entera en la '
          'heladera. A las 17:00 quedaba media. Alguien de la casa no está diciendo la verdad.',
 'mundo': 'En el cumpleaños de Sofi desapareció media torta de chocolate con crema de la heladera, entre las '
          '16:00 y las 17:00.',
 'escena': [{'id': 'heladera',
             'nombre': 'La heladera',
             'texto': 'La torta está {{cortada prolijamente|m:2}} con un cuchillo grande. La manija tiene '
                      'crema.'},
            {'id': 'banqueta',
             'nombre': 'La cocina',
             'texto': 'La banqueta está lejos de la heladera. El cuchillo grande se guarda en el estante más '
                      'alto. El hermanito de Sofi, {{Tobi|s:tobi}}, anduvo por acá.'},
            {'id': 'servilleta',
             'nombre': 'Tacho de basura',
             'texto': 'Una servilleta con crema, hecha un bollo, y el {{envoltorio de un '
                      'chocolatín|p:chocolate}}.'},
            {'id': 'sillon',
             'nombre': 'El sillón',
             'texto': 'Los anteojos del {{tío Beto|s:beto}}, con una {{manchita blanca|p:mancha}} en el '
                      'marco.'}],
 'pericias': [{'id': 'mancha',
               'nombre': 'Analizar la mancha de los anteojos',
               'espera': 1,
               'pista': {'escena': [], 'palabras': []},
               'texto': 'Es crema de la torta. Fresca. Esta semana {{alguien de la casa arrancó una '
                        'dieta|m:1}}.'},
              {'id': 'chocolate',
               'nombre': 'Analizar una boca manchada',
               'espera': 1,
               'pista': {'escena': [], 'palabras': []},
               'texto': '{{Tobi|s:tobi}} tiene la boca manchada, pero es de chocolatín, no de la torta. No '
                        'tiene crema. Igual, le encanta {{hacer bromas|m:0}}.'}],
 'sospechosos': [{'id': 'tobi',
                  'nombre': 'Tobi',
                  'rol': '8 años, hermanito de Sofi',
                  'ficha': 'Tiene la boca manchada de marrón.',
                  'secreto': 'NO tocaste la torta. Comiste un chocolatín que te habían prohibido antes de la '
                             'merienda. No llegás al estante del cuchillo. Desde el patio viste por la '
                             'ventana al tío Beto parado frente a la heladera.',
                  'actitud': 'Nene nervioso; niega el chocolatín al principio. Con trato amable contás todo.',
                  'reacciones': {'chocolate': 'Admitís el chocolatín, aliviado, y contás que viste al tío.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Hay rastros de chocolate.'},
                 {'id': 'abuela',
                  'nombre': 'Abuela Marta',
                  'rol': 'la que hizo la torta',
                  'ficha': 'Estuvo inflando globos.',
                  'secreto': 'NO comiste torta. Inflaste globos en el comedor. A las 16:30 escuchaste la '
                             'heladera y el tío Beto no estaba en el sillón. El tío empezó una dieta y te '
                             'pidió que no le ofrezcas dulces.',
                  'actitud': 'Cariñosa y distraída; protegés a todos.',
                  'reacciones': {},
                  'porque': 'Hizo la torta.'},
                 {'id': 'beto',
                  'nombre': 'Tío Beto',
                  'rol': 'el tío que está a dieta',
                  'ficha': 'Dice que durmió la siesta.',
                  'secreto': 'SOS EL CULPABLE. Estás a dieta y no aguantaste: comiste media torta a las '
                             '16:30 y te limpiaste con una servilleta. Decís que dormiste en el sillón toda '
                             'la hora.',
                  'actitud': 'Gracioso y exagerado, acusás a Tobi. Con dos pruebas confesás muerto de '
                             'vergüenza.',
                  'reacciones': {'mancha': 'Tartamudeás una excusa absurda.',
                                 'servilleta': 'Te ponés colorado.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Algo suyo quedó en el sillón.'}],
 'solucion': {'culpable': 'beto',
              'motivo': 1,
              'motivos': ['Hacerle una broma a Sofi',
                          'No aguantó la dieta',
                          'Quería guardarla para después',
                          'Celos porque no era su cumpleaños'],
              'claves': ['banqueta', 'sillon', 'mancha'],
              'relato': 'Tobi no llegaba al cuchillo y su mancha era de chocolatín. La crema en los anteojos '
                        'delató al tío Beto, que rompió la dieta.'},
 'chispas': True,
 'menciones': [['tobi|hermanito', ['s:tobi']],
               ['beto|tio', ['s:beto']],
               ['dieta', ['m:1']],
               ['crema', ['p:mancha']],
               ['chocolatin', ['p:chocolate']]]}
