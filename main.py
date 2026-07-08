from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton

class ProyectoKivyMD(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Teal"
        screen = MDScreen()
        
        boton = MDRaisedButton(
            text="Entorno configurado con éxito",
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        
        screen.add_widget(boton)
        return screen

if __name__ == "__main__":
    ProyectoKivyMD().run()