from kivy.lang import Builder
from kivymd.app import MDApp


class ConversorApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Green"
        return Builder.load_file("Conversor.kv")

    def switch_theme(self):
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )


if __name__ == "__main__":
    ConversorApp().run()
