# SPOILERS: este archivo contiene la solución del caso.
CASO = {'id': 'la-ultima-funcion',
 'titulo': 'La última función',
 'dificultad': 'media',
 'autor': 'Duelo Detective',
 'intro': 'Córdoba, sábado. Nora Salvatierra (52), actriz y directora, apareció muerta al pie de la pasarela '
          'técnica de su teatro, horas después de un estreno ovacionado. La policía quiere cerrarlo como '
          'accidente. El fiscal no está convencido: Nora le tenía vértigo a casi todo, menos a una cosa que '
          'nadie te va a contar sin que preguntes bien.',
 'mundo': 'Nora Salvatierra, directora del Teatro La Candela, murió el viernes a la noche al caer de la '
          "pasarela técnica. Esa noche estrenó 'La casa de sal', una obra presentada como escrita por ella. "
          'Después de la función quedaron en el teatro pocas personas.',
 'escena': [{'id': 'pasarela',
             'nombre': 'La pasarela',
             'texto': 'La baranda está entera, sin roturas. Para caer hay que pasar por encima o que te '
                      'empujen. Arriba hay {{polvo de resina|x}} y {{marcas de dos calzados|p:zapatos}}.'},
            {'id': 'camarin',
             'nombre': 'Camarín de Nora',
             'texto': 'Flores, dos tazas de té usadas y un anónimo arrugado: {{«Ese papel tenía que ser '
                      'mío»|m:1}}. {{El celular|p:mensaje}} está sobre la mesa. La tarjeta de las flores la '
                      'firma la suplente, {{Elena Paz|s:elena}}.'},
            {'id': 'taller',
             'nombre': 'Taller de vestuario',
             'texto': 'Está {{pared de por medio|x}} con el escenario. El vestido de la suplente, con un '
                      'desgarro, está cosido a medias. La máquina está enfundada.'},
            {'id': 'cuaderno',
             'nombre': 'Cuaderno viejo en un baúl',
             'texto': "Borradores de 'La casa de sal' {{escritos a mano|p:letra}}, con fechas de hace nueve "
                      'años. No tiene nombre en la tapa.'},
            {'id': 'contrato',
             'nombre': 'Carpeta del productor',
             'texto': "Contrato para filmar 'La casa de sal'. Figura como {{única autora|m:2}} Nora "
                      'Salvatierra. Se iba a anunciar el sábado. Lo armó el productor, {{Ricardo '
                      'Molina|s:ricardo}}, que {{arrastra deudas del teatro|m:0}} y esa noche {{se fue en '
                      'taxi|p:taxi}}.'}],
 'pericias': [{'id': 'forense',
               'nombre': 'Informe forense',
               'espera': 0,
               'texto': 'Muerte por la caída, entre las {{23:00 y las 23:45|p:consola}}. Marcas leves en un '
                        'antebrazo, compatibles con un forcejeo. A la pasarela sube a diario el iluminador, '
                        '{{Bruno Ibarra|s:bruno}}. En la compañía se hablaba de {{despidos|m:3}}.'},
              {'id': 'mensaje',
               'nombre': 'Mensajes del celular de Nora',
               'espera': 2,
               'texto': '23:04, enviado a un contacto guardado como «C»: {{«Subí donde ensayábamos de '
                        'chicas. Ahí no escucha nadie»|x}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'consola',
               'nombre': 'Registro de la consola de luces y sonido',
               'espera': 3,
               'texto': 'Una secuencia automática corrió sola de 23:15 a 23:30, programada para probar la '
                        'escena de la tormenta. A las 23:20 sonaron truenos a todo volumen. Cualquiera '
                        'pegado al escenario los escuchaba.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'letra',
               'nombre': 'Peritaje caligráfico del cuaderno',
               'espera': 5,
               'requiere': ['cuaderno'],
               'texto': 'La letra del cuaderno NO es de Nora. Coincide con las etiquetas de talles del '
                        '{{taller de vestuario|m:2}}.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'zapatos',
               'nombre': 'Cotejo de calzado',
               'espera': 5,
               'requiere': ['pasarela'],
               'texto': 'Hay resina de la pasarela en las zapatillas del {{iluminador|s:bruno}} (sube todos '
                        'los días) y en unas chatitas de trabajo del taller de vestuario, que se lavaron '
                        'hace poco sin quitarla del todo.',
               'pista': {'escena': [], 'palabras': []}},
              {'id': 'taxi',
               'nombre': 'Recibo de taxi del productor',
               'espera': 2,
               'texto': '{{Ricardo Molina|s:ricardo}} subió a un taxi en la puerta del teatro a las 22:58.',
               'pista': {'escena': [], 'palabras': []}}],
 'sospechosos': [{'id': 'bruno',
                  'nombre': 'Bruno Ibarra',
                  'rol': '30 años, iluminador',
                  'ficha': 'Nora lo había despedido esa semana.',
                  'secreto': 'NO la mataste. Mentís diciendo que estuviste en la cabina hasta las 23:45. En '
                             'realidad dejaste la secuencia de tormenta corriendo sola y te fuiste a fumar a '
                             'la vereda con Elena de 23:10 a 23:40; no querés admitir que abandonaste el '
                             'puesto ni comprometerla. Antes de salir viste que se cerraba la puerta de la '
                             'escalera a la pasarela, no viste quién.',
                  'actitud': 'Bronca contra Nora, contestador. Aflojás si no te acusan.',
                  'reacciones': {'consola': 'Admitís que es automática y te ponés muy nervioso.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Alguien sube seguido a la pasarela.'},
                 {'id': 'clara',
                  'nombre': 'Clara Salvatierra',
                  'rol': '49 años, vestuarista, hermana de Nora',
                  'ficha': 'La acompañó toda la vida.',
                  'secreto': "SOS LA ASESINA. 'La casa de sal' la escribiste vos; Nora la firmó y esa noche "
                             'te confirmó que también firmaba la película. Te citó en la pasarela, donde '
                             'ensayaban de chicas; discutieron, la empujaste. Tu versión: a las 22:50 '
                             'tomaron té en el camarín, después cosiste el vestido de Elena en el taller '
                             "hasta las 23:45 y 'estaba todo en silencio'. No escuchaste los truenos porque "
                             'estabas arriba discutiendo y no sabés que sonaron, así que sostenés el '
                             'silencio.',
                  'actitud': 'Dulce, dolida, muy colaboradora; aportás sospechas suaves sobre Ricardo y '
                             'Elena. Defendés que la obra era de Nora. Jamás confesás salvo que junten '
                             'autoría, cita en la pasarela y mentira del taller. Si te hablan de la obra con '
                             'admiración se te escapa orgullo de autora.',
                  'reacciones': {'consola': 'Improvisás que tenías auriculares o que te dormiste; te '
                                            'contradecís.',
                                 'letra': 'Silencio largo; decís que solo le pasabas en limpio.',
                                 'mensaje': 'Decís que «C» puede ser cualquiera.',
                                 'zapatos': 'Decís que subís a colgar telas.'},
                  'porque': 'Es la hermana y única familia de Nora.'},
                 {'id': 'elena',
                  'nombre': 'Elena Paz',
                  'rol': '26 años, actriz suplente',
                  'ficha': 'Quería el protagónico.',
                  'secreto': 'NO la mataste. Escribiste el anónimo y te morís de vergüenza. Estuviste '
                             'fumando afuera con Bruno de 23:10 a 23:40. Se te desgarró el vestido y se lo '
                             'dejaste a Clara a las 22:45. Cuando entraste, a las 23:40, el taller estaba '
                             'vacío con la luz prendida.',
                  'actitud': 'Dramática, llorosa; primero negás el anónimo.',
                  'reacciones': {'camarin': 'Te quebrás con el anónimo.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Un anónimo y un vestido de actriz.'},
                 {'id': 'ricardo',
                  'nombre': 'Ricardo Molina',
                  'rol': '58 años, productor',
                  'ficha': 'Debía mucha plata y el teatro tenía seguro.',
                  'secreto': 'NO la mataste. Inflaste gastos del teatro y ocultás eso. Te fuiste 22:58 en '
                             'taxi. Sabés que de chicas las hermanas ensayaban a escondidas en la pasarela '
                             'del teatro del padre: era el único lugar alto al que Nora no le tenía miedo. '
                             'También sabés que Nora nunca había escrito nada antes.',
                  'actitud': 'Vendedor, evasivo, cambia de tema hacia la plata.',
                  'reacciones': {'contrato': 'Defendés el contrato; si insisten admitís tus dudas sobre '
                                             'quién escribía.'},
                  'pista': {'escena': [], 'palabras': []},
                  'porque': 'Su carpeta guardaba un contrato.'}],
 'solucion': {'culpable': 'clara',
              'motivo': 2,
              'motivos': ['Cobrar el seguro para tapar deudas',
                          'Quedarse con el protagónico',
                          'Que Nora firmara como propia una obra ajena',
                          'Vengarse por un despido'],
              'claves': ['cuaderno', 'letra', 'contrato', 'mensaje', 'consola'],
              'relato': 'Clara escribió la obra. Nora iba a firmar también la película y la citó arriba, '
                        'donde ensayaban de chicas. Clara la empujó. Mintió sobre haber cosido en silencio: '
                        'a las 23:20 los truenos habrían sido imposibles de ignorar en el taller, y el '
                        'vestido quedó a medias.'},
 'chispas': True,
 'menciones': [['bruno|iluminador', ['s:bruno']],
               ['elena|suplente', ['s:elena']],
               ['ricardo|molina|productor', ['s:ricardo']],
               ['consola|tormenta|truenos', ['p:consola']],
               ['taxi', ['p:taxi']],
               ['mensaje|celular', ['p:mensaje']],
               ['zapatillas|chatitas|resina', ['p:zapatos']],
               ['cuaderno', ['p:letra']],
               ['casa de sal|la obra', ['m:2']]]}
