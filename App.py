from kivy.lang import Builder
from kivymd.app import MDApp


class ConversorApp(MDApp):
    def build(self):
        # Definimos las tasas base (prueba)
        self.tasas: dict[str:float] = {"dolar": 535.39, "euro": 623.50, "USDT": 632.19}

        # Seteamos al dolar cómo moneda por defecto
        self.moneda_actual = "dolar"
        self.theme_cls.primary_palette = "Green"
        return Builder.load_file("Conversor.kv")

    def switch_theme(self):
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )

    def set_currency(self, moneda):
        """Cambia la moneda actual y fuerza el recalculo si ya hay datos escritos"""
        self.moneda_actual = moneda

        # Obtenemos los datos del textfield usando su id:
        root = self.root
        input_divisa = root.ids.input_divisa

    def realizar_conversion(self, widget, texto, es_divisa_a_bs):
        # 1. TRUCO: Solo convertir si el usuario está escribiendo en este campo exacto
        if not widget.focus:
            return

        # 2. Reemplazamos coma por punto por si el usuario usa teclado en español
        texto = texto.replace(",", ".")

        try:
            valor = float(texto)
            if es_divisa_a_bs:
                # De Divisa a Bolívares
                resultado = valor * self.moneda_actual
                self.root.ids.input_bolivares.text = f"{resultado:.2f}"
            else:
                # De Bolívares a Divisa
                resultado = valor / self.moneda_actual
                self.root.ids.input_divisa.text = f"{resultado:.2f}"
        except ValueError:
            # Si el usuario borra todo o escribe letras, limpiamos el otro campo
            if es_divisa_a_bs:
                self.root.ids.input_bolivares.text = ""
            else:
                self.root.ids.input_divisa.text = ""


if __name__ == "__main__":
    ConversorApp().run()
