from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.02, 0.04, 0.10, 1)


class CaranneApp(App):

    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        self.show_home()
        return self.layout

    def show_home(self):
        self.layout.clear_widgets()

        title = Label(
            text="[b]CARANNE AI CYBER ULTIMATE[/b]",
            markup=True,
            font_size="22sp",
            size_hint=(1, 0.2)
        )
        self.layout.add_widget(title)

        creator = Label(
            text="Créateur : Caranne Kevine",
            font_size="14sp",
            size_hint=(1, 0.1)
        )
        self.layout.add_widget(creator)

        options = [
            ("Assistant IA", self.assistant),
            ("Laboratoire Cyber", self.cyber),
            ("Informations système", self.system),
            ("Informations batterie", self.battery),
            ("Quitter", self.stop)
        ]

        for name, action in options:
            btn = Button(
                text=name,
                size_hint=(1, None),
                height=55,
                background_color=(0.05, 0.35, 0.85, 1)
            )
            btn.bind(on_press=action)
            self.layout.add_widget(btn)

    def show_page(self, title, message):
        self.layout.clear_widgets()

        self.layout.add_widget(Label(
            text=f"[b]{title}[/b]\n\n{message}",
            markup=True,
            font_size="18sp"
        ))

        back = Button(
            text="Retour à l'accueil",
            size_hint=(1, None),
            height=55
        )
        back.bind(on_press=lambda x: self.show_home())
        self.layout.add_widget(back)

    def assistant(self, instance):
        self.show_page(
            "ASSISTANT IA",
            "Bienvenue dans CARANNE AI.\n\n"
            "Ton assistant intelligent sera développé ici."
        )

    def cyber(self, instance):
        self.show_page(
            "LABORATOIRE CYBER",
            "Espace de sécurité informatique.\n\n"
            "Diagnostic et apprentissage de la cybersécurité."
        )

    def system(self, instance):
        self.show_page(
            "INFORMATIONS SYSTÈME",
            f"Plateforme : Android\n"
            f"Application : CARANNE AI CYBER ULTIMATE"
        )

    def battery(self, instance):
        self.show_page(
            "BATTERIE",
            "Module de surveillance de la batterie.\n"
            "La lecture réelle sera ajoutée ensuite."
        )


if __name__ == "__main__":
    CaranneApp().run()
