from pyrogram.filters import inline_keyboard
from pyrogram.types import KeyboardButton
from pyrogram.types import ReplyKeyboardMarkup
from pyrogram.types import InlineKeyboardButton
from pyrogram.types import InlineKeyboardMarkup
from pyrogram import emoji

boton_info = KeyboardButton(f'{emoji.INFORMATION}Info')
boton_game = KeyboardButton (f'{emoji.VIDEO_GAME}Juego')
boton_perfil = KeyboardButton(f'{emoji.MONKEY_FACE} Perfil')

boton_piedra_papel_o_tijera = KeyboardButton(f'{emoji.ROCK}Piedra, papel, tijera')
boton_aventura = KeyboardButton(f'{emoji.WOMAN_DANCING}Aventura')
boton_volver = KeyboardButton(f'{emoji.BLUE_CIRCLE}Volver')

boton_piedra = KeyboardButton (f'{emoji.ROCK}Piedra')
boton_papel = KeyboardButton (f'{emoji.NEWSPAPER}Papel')
boton_tijera = KeyboardButton(f'{emoji.SCISSORS}Tijera')
boton_back = KeyboardButton (f'{emoji.BACK_ARROW}Volver')
boton_imagen = KeyboardButton(f'{emoji.FRAMED_PICTURE}Generar imagenes')
boton_domicilio = KeyboardButton (f'{emoji.PIZZA}Comidas rápidas')
kb_main =ReplyKeyboardMarkup(
    keyboard= [
        [boton_info,boton_perfil, boton_game, boton_imagen,
         boton_domicilio],
    ],
    resize_keyboard=True
)

juegos_disponibles = ReplyKeyboardMarkup(
    keyboard=[
        [boton_piedra_papel_o_tijera],
        [boton_aventura, boton_volver]
    ],
    resize_keyboard=True
)

Juego_piedra = ReplyKeyboardMarkup (
    keyboard=[
        [boton_piedra],
        [boton_papel, boton_tijera],
        [boton_back]
    ],
    resize_keyboard= True
)
InlineKeyboardButton ('Empezar pedido',
                      callback_data='pedido')
inline_pedido = InlineKeyboardMarkup ([
    [InlineKeyboardButton('¿Qué deseas pedir?', callback_data='pedido')],
])


InlineKeyboardButton ('Empezar una orden',
                      callback_data='start_quest')
inline_kb_start_quest = InlineKeyboardMarkup([
    [InlineKeyboardButton('Vamos allá', callback_data='start_quest')],
])

InlineKeyboardButton('Paso dos',
                     callback_data='guess')
inline_bienvenido_start_quest = InlineKeyboardMarkup ([
    [InlineKeyboardButton('Bienvenido', callback_data='guess')],

])

InlineKeyboardButton('Opciones',
                     callback_data = 'opciones')
inline_opciones = InlineKeyboardMarkup([
    [InlineKeyboardButton('El valle del rey', callback_data='velleyking')], [InlineKeyboardButton ('Franjas Hades', callback_data= 'Hades')]
])

InlineKeyboardButton ('valle',
                       callback_data = 'valle')
inline_valle = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('Entrar', callback_data='enter')], [InlineKeyboardButton ('Rodearlo', callback_data= 'cruce')]
])

InlineKeyboardButton ('adentro',
                      callback_data = 'adentro')
inline_adentro_del_castillo = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('Ayudarle a escapar', callback_data='princesa')], [InlineKeyboardButton ('Ignorarla y seguir husmeando', callback_data= 'ignorante')]
])

InlineKeyboardButton ('ayudar',
                      callback_data = 'ayudar')
inline_ayudar = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('¡En honra buena! Has ganado', callback_data= 'ganado')]
])

InlineKeyboardButton ('husmear',
                      callback_data = 'husmear')
inline_husmear = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('Estas fuera.', callback_data= 'estasfuera')]
])

InlineKeyboardButton ('evitarlo',
                      callback_data = 'evitarlo')
inline_evitar_el_castillo = InlineKeyboardMarkup ([
    [InlineKeyboardButton (' Fin del juego', callback_data='Findeljuego')]
])


InlineKeyboardButton ('franjas',
                      callback_data = 'franjas')
inline_franjas = InlineKeyboardMarkup ([
    [InlineKeyboardButton('Esconderte', callback_data='escondido')], [InlineKeyboardButton('Pelear', callback_data= 'combate')]
])

InlineKeyboardButton ('ocultarse',
                      callback_data= 'ocultarse')
inline_oculto_en_franjas_hades = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('GAME OVER', callback_data='juegofinalizado')]
])


InlineKeyboardButton ('lucha',
                      callback_data = 'lucha')
inline_lucha = InlineKeyboardMarkup ([
    [InlineKeyboardButton('Recogerlo', callback_data='tomarlo')],[InlineKeyboardButton('Salir de las franjas', callback_data = 'irse')]
])

InlineKeyboardButton ('mapa',
                      callback_data = 'mapa')
inline_mapa_recogido = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('Infiltrarse con bajo perfil', callback_data = 'infiltrarse')], [InlineKeyboardButton ('Forzar la cerradura', callback_data = 'forzar')]
])

InlineKeyboardButton ('salir',
                      callback_data = 'salir')
inline_salir_de_las_franjas = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('GAME OVER', callback_data='juegoperdido')]
])

InlineKeyboardButton ('infiltrado',
                      callback_data = 'infiltrado')
inline_infiltrado = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('Felicidades, ganaste', callback_data = 'juegoganado')],
])

InlineKeyboardButton ('cerradura',
                      callback_data ='cerradura')
inline_cerradura = InlineKeyboardMarkup ([
    [InlineKeyboardButton ('GAME OVER', callback_data = 'gameover')],
])

