import json
import asyncio
import config
import requests

HEADERS = {
    'X-KEY': f'Key {config.API_KEY}',
    'X-SECRET': f'Secret {config.SECRET_KEY}'
}
URL = 'https://api-key.fusionbrain.ai/'

async def generate (prompt):
 params = {
        "type": "GENERATE",
        "style": "UHD",
        "negativePromptDecoder": "acidity, opaque",
        "numImages": 1,
        "width": 1024,
        "height": 1024,
        "generateParams": {'query':prompt}
    }
 response = requests.get(URL + 'key/api/v1/pipelines',
                         headers=HEADERS )
 data = response.json()
 generar_images = data[0]['id']

 files= {
    'pipeline_id': (None, generar_images),
    'params': (None, json.dumps(params), 'application/json'),
 }

 response = requests.post(URL + 'key/api/v1/pipeline/run',
                         headers = HEADERS, files = files)
 data = response.json()
 print (data)
 attemps = 0
 while attemps < 40:
    response = requests.get(URL + 'key/api/v1/pipeline/status/' + data['uuid'],
                            headers = HEADERS)
    data = response.json()
    if data ['status'] == 'DONE':
      return data['result']['files']
    attemps += 1
    await asyncio.sleep(3)