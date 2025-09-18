import reflex as rx

config = rx.Config(
    app_name="web_prueba",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)