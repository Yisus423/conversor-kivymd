from kivy.lang import Builder
from kivymd.app import MDApp


class ConversorApp(MDApp):
    def build(self):
        self.theme_cls.dynamic_color = True
        return Builder.load_file("Conversor.kv")


if __name__ == "__main__":
    ConversorApp().run()
