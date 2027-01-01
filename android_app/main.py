from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.03, 0.05, 0.12, 1)

class CaranneApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        titre = Label(
            text="CARANNE AI CYBER ULTIMATE",
            font_size="22sp",
            bold=True
        )

        layout.add_widget(titre)

        options = [
            "Assistant IA",
            "Laboratoire Cyber",
            "Informations système",
            "Informations batterie",
            "Quitter"
        ]

        for option in options:
            bouton = Button(
                text=option,
                size_hint=(1, None),
                height=55,
                background_color=(0.05, 0.35, 0.85, 1)
            )
            layout.add_widget(bouton)

        return layout


if __name__ == "__main__":
    CaranneApp().run()
