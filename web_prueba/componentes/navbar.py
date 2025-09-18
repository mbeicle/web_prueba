# Diseño de la barra de navegación web

import reflex as rx

def navbar_link(text: str, url: str) -> rx.Component:
    return rx.link(
        rx.text(text, size='4', weight='medium'), href=url
    )


def navbar() -> rx.Component:
    # Barra de navegación
    return rx.box(
        rx.hstack(
            rx.hstack(
                navbar_link("Home", "/#"),
                navbar_link("About me", "/#"),
                navbar_link("My works", "/#"),
                navbar_link("Contact", "/#"),
                justify="end",
                spacing="5",
                ),
            justify="end",
            align_items="center"
        ),
        rx.vstack(
            rx.flex(
                rx.avatar(src="/logo.jpg", fallback="BB", size="6", radius='full'),
                rx.text("Bea Beigveder", weight="bold", size="2"),
                rx.text("@beabeiper", color_scheme="gray"),
                rx.button(
                    "Edit Profile",
                    color_scheme="indigo",
                    variant="solid"
                ),
            direction="column",
            spacing="1",
            ),
        ),
    ),