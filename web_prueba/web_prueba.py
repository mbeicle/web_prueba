# Fichero main de la aplicación web

import reflex as rx
from web_prueba.componentes.navbar import navbar


class State(rx.State):
    """The app state."""

def index() -> rx.Component:
    # Welcome Page (Index)
    return navbar()
    


app = rx.App()
app.add_page(index)
#app.compile()