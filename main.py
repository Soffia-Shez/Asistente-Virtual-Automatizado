from pyrogram import Client, filters
from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup
import config
import keyboards
import datetime
import random
import base64
import os
import time
from pyrogram import emoji
from pyrogram.types import ForceReply
from FusionBrain_AI import generate

date_time = datetime.datetime.now()

def button_filter (button: KeyboardButton): #cambio
  async def func(_, __, msg):
    return msg.text == button.text
  return filters.create(func, "ButtonFilter", button_text = button.text)

bot_raquel = Client(
    api_id = config.API_ID,
    api_hash = config.API_HASH,
    bot_token= config.BOT_TOKEN,
    name= "Rraquel_madeinMedellin_bot"
)


@bot_raquel.on_message(filters.command("start"))
async def start(bot_raquel, message):
    await message.reply("¡Bienvenido! Le saluda Raquel.",
                        reply_markup=keyboards.kb_main)

@bot_raquel.on_message(filters.command("sticker"))
async def sticker (bot_raquel, message):
    await bot_raquel.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOsJhoSyxRin5bCMoqTdIU-U7Ur5NNuQAC4AMAAkcVaAnD2anUyhq1azYE")

@bot_raquel.on_message(filters.command("info") | button_filter(keyboards.boton_info))
async def info (bot_raquel, message):
    await message.reply("Los comandos que hasta el momento se encuentran disponibles son: 1. /start 2. /sticker 3. /info 4. /time")

@bot_raquel.on_message(filters.command("tiempo"))
async def tiempito_del_relojj (bot_raquel, message):
    await message.reply("Hora:")
    await message.reply(date_time.time())
    await message.reply("Fecha:")
    await message.reply(date_time.date())

@bot_raquel.on_message (filters.command("game") | button_filter(keyboards.boton_game))
async def game_on (bot_raquel, message):
    await message.reply("Juegos para su elección:",
                        reply_markup=keyboards.juegos_disponibles)

@bot_raquel.on_message (filters.command("PPT") | button_filter(keyboards.boton_piedra_papel_o_tijera))
async def PPT (bot_raquel, message):
    await message.reply("Su turno",
                        reply_markup=keyboards.Juego_piedra)


@bot_raquel.on_message(button_filter(keyboards.boton_piedra) |
                       button_filter(keyboards.boton_papel) |
                       button_filter(keyboards.boton_tijera)
                       )
async def choice_ppp (bot_raquel, message):
    piedra = keyboards.boton_piedra.text
    papel = keyboards.boton_papel.text
    tijera = keyboards.boton_tijera.text
    usuario = message.text
    computador = random.choice ([piedra, papel, tijera])
    await message.reply (f'Mi elección: {computador}')

    if usuario == computador:
     await message.reply ("Es un empate.")
    elif (usuario == piedra and computador == tijera) or \
         (usuario == tijera and computador == papel) or \
         (usuario == papel and computador == piedra):
        await message.reply ("Has ganado.")
    else:
        await message.reply ("Gané Jajaja")

@bot_raquel.on_message(filters.command("back") | button_filter(keyboards.boton_back))
async def back (bot_raquel, message):
    back = keyboards.boton_back.text
    await message.reply("Escribe /game para ver nuevamente el menú anterior ;)")

@bot_raquel.on_message(filters.command("volver") | button_filter(keyboards.boton_volver))
async def volver (bot_raquel, message):
    volver = keyboards.boton_volver.text
    await message.reply("Escribe /start para ver la volver")


@bot_raquel .on_message (filters.command("Domicilio") | button_filter(keyboards.boton_domicilio))
async def Domicilio (bot_raquel, message):
    domicilio = keyboards.boton_domicilio.text
    await message.reply ('Hola, soy Raquel, el día de hoy tomaré su orden.',
                         reply_markup=keyboards.inline_pedido)

-------------------------------------------------------------
@bot_raquel.on_message(filters.command("aventura") | button_filter(keyboards.boton_aventura))
async def aventura (bot_raquel, message):
    aventura = keyboards.boton_aventura.text
    await message.reply("¿Te gustaría iniciar un nuevo viaje lleno de magia y misterio?",
                        reply_markup=keyboards.inline_kb_start_quest)

@bot_raquel.on_callback_query()
async def saludo (bot_raquel, query):
    if query.data == 'start_quest':
        await query.message.reply_text("¡Bienvenido a la búsqueda del tesoro!",
                                       reply_markup=keyboards.inline_bienvenido_start_quest)

    elif query.data == 'guess':
        await query.message.reply_text ('Tienes dos opciones de trayecto para empezar:',
                                        reply_markup=keyboards.inline_opciones)

    elif query.data == 'velleyking':
        await query.message.reply_text ('Has cruzado por el Valle del Rey y te topaste con un castillo precioso, el tesoro consiste en joyas de la corona, ¿qué prefieres hacer?:',
                                                                          reply_markup=keyboards.inline_valle)

    elif query.data == 'enter':
        await query.message.reply_text ('Entraste y hallaste una princesa que aclama por tu ayuda, vas a:',
                                            reply_markup=keyboards.inline_adentro_del_castillo)

    elif query.data == 'princesa':
        await query.message.reply_text ('La princesa, en recompensa por rescatarla de apuros, te ha revelado el tesoro real',
                                            reply_markup=keyboards.inline_ayudar)

    elif query.data == 'ignorante':
        await bot_raquel.answer_callback_query ( query.id, text= 'La noche cayó y con ello se reforzó la seguridad del palacio, el rey pide tu ejecución inmediata porque te considera un espía. '
                                                                 'GAME OVER',
                                            show_alert=True)
    elif query.data == 'cruce':
        await bot_raquel.answer_callback_query ( query.id, text= '¡Oh no!, te atraparon los soldados',
                                            show_alert=True)
    elif query.data == 'Hades':
        await query.message.reply_text ('Entraste a las Franjas topándote con tres criaturas exóticas, vas a:',
                                        reply_markup=keyboards.inline_franjas)
    elif query.data == 'escondido':
        await bot_raquel.answer_callback_query ( query.id, text= 'Buscaste refugio tras varios arbustos pero terminaron por encontrarte...',
                                            show_alert=True)
    elif query.data == 'combate':
        await query.message.reply_text ('Después de una batalla ardua los derrotaste y apareció un pedazo de papel viejo',
                                        reply_markup=keyboards.inline_lucha)


    elif query.data == 'tomarlo':
        await query.message.reply_text ('Resultó ser un mapa mágico, lo seguiste y te llevó hasta la bóveda de un castillo',
                                            reply_markup=keyboards.inline_mapa_recogido)

    elif query.data == 'irse':
        await bot_raquel.answer_callback_query ( query.id, text= 'Por salir de las opciones de trayecto: PIERDES EL JUEGO',
                                            show_alert=True)

    elif query.data == 'infiltrarse':
        await query.message.reply_text ('¡Lograste llevarte el tesoro en una escapada exitosa!',
                                            reply_markup=keyboards.inline_infiltrado)

    elif query.data == 'forzar':
        await bot_raquel.answer_callback_query ( query.id, text= 'Encontraste el tesoro pero los guardias que custodian la corona te atraparon...',
                                            show_alert=True)

@bot_raquel.on_message(filters.command("perfil")| button_filter(keyboards.boton_perfil))
async def perfil (bot_raquel, message):
    perfil = keyboards.boton_perfil.text
    await message.reply("¡Hola! Soy Raquel, este es mi usuario: @Rraquel_madeinMedellin_bot")

query_text = '"Introduce tu solicitud para generar una imagen"'
@bot_raquel.on_message (button_filter(keyboards.boton_imagen))
async def imagen_boton (bot_raquel, message):
    imagen_boton = keyboards.boton_imagen.text
    await message.reply (query_text, reply_markup=ForceReply(True))

@bot_raquel.on_message (filters.reply)
async def reply (bot_raquel, message):
    if message.reply_to_message.text == query_text:
        query = message.text
        await message.reply_text(f"Se está generando la imagen a petición de **{query}**")
        images = await generate(query)
        if images:
            image_data =base64.b64decode(images [0])
            output_folder = "images"
            timestamp = int(time.time())
            file_name = f'image_{timestamp}.jpg'
            full_path = os.path.join(output_folder, file_name)
            img_num = random.randint(1, 99)
            with open (full_path, 'wb') as file:
                file.write(image_data)
            await bot_raquel.send_photo(message.chat.id, full_path,
                                        reply_to_message_id=message.id,
                                        reply_markup=keyboards.kb_main)
        else:
            await message.reply_text ('Error, prueba de nuevo',
                                      reply_to_message_id=message.id,
                                      reply_markup=keyboards.kb_main)
    else:
        await message.reply_text ('Introduce la solicitud (Por ejemplo: /image Rabitt with green skate)')



@bot_raquel.on_message(filters.text & filters.command)
async def echo(client, message):
    texto_del_usuario = message.text.lower()
    if texto_del_usuario== "hola":
        await message.reply("¡Hola, me da mucho gusto leerte!") # message.reply le dice al bot que responda al mensaje con...
    elif texto_del_usuario== "chao" or texto_del_usuario == "bye":
        await message.reply("Hasta la próxima, ten un lindo día.")
    else:
            await message.reply(f"Escribiste: {message.text}")

print("Raquel se ha inicializado...")
bot_raquel.run()
