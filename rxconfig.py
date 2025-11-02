import reflex as rx

config = rx.Config(
    app_name="ReflexApps",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)