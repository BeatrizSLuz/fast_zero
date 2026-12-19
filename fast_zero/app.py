from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fast_zero.schemas import MensagemSchema

app = FastAPI()


@app.get('/', status_code=HTTPStatus.OK, response_model=MensagemSchema)
def read_root():
    return {'message': 'Olá Mundo!'}


@app.get(
    '/ola-html',
    status_code=HTTPStatus.OK,
    response_class=HTMLResponse,
)
def ola_mundo_html():
    return """
    <html>
      <head>
        <title>Olá mundo em HTML</title>
      </head>
      <body>
        <h1>Olá Mundo!</h1>
        <p>Resposta em HTML feita com FastAPI.</p>
      </body>
    </html>"""
