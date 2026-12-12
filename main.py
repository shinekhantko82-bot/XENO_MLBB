from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

Window.clearcolor = (0.035, 0.035, 0.045, 1)

RED = (0.85, 0.02, 0.06, 1)
DARK = (0.09, 0.09, 0.11, 1)
WHITE = (1, 1, 1, 1)

class XenoApp(App):

    def build(self):
        self.title = "XENO MLBB TOOLS"

        root = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(12)
        )

        title = Label(
            text="[color=ff2020][b]XENO[/b][/color]\n[color=ffffff]MLBB TOOLS[/color]",
            markup=True,
            font_size="30sp",
            size_hint_y=None,
            height=dp(105)
        )
        root.add_widget(title)

        subtitle = Label(
            text="ALL IN ONE GAMING TOOL",
            color=(0.7, 0.7, 0.7, 1),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(subtitle)

        scroll = ScrollView()
        menu = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None
        )
        menu.bind(minimum_height=menu.setter("height"))

        features = [
            ("HERO DATABASE", self.hero),
            ("HERO BUILD GUIDE", self.build_guide),
            ("DIAMOND CALCULATOR", self.diamond),
            ("SKIN DATABASE", self.skins),
            ("WIN RATE CALCULATOR", self.winrate),
            ("ABOUT XENO", self.about)
        ]

        for name, action in features:
            btn = Button(
                text=name,
                size_hint_y=None,
                height=dp(55),
                background_normal="",
                background_color=RED,
                color=WHITE,
                bold=True
            )
            btn.bind(on_press=action)
            menu.add_widget(btn)

        scroll.add_widget(menu)
        root.add_widget(scroll)

        footer = Label(
            text="XENO TOOLS • VERSION 1.0",
            size_hint_y=None,
            height=dp(35),
            color=(0.7, 0.7, 0.7, 1)
        )
        root.add_widget(footer)

        return root

    def show(self, title, message):
        box = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )
        box.add_widget(Label(text=message))
        close = Button(
            text="CLOSE",
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=RED
        )
        box.add_widget(close)

        popup = Popup(
            title=title,
            content=box,
            size_hint=(0.88, 0.55)
        )
        close.bind(on_press=popup.dismiss)
        popup.open()

    def hero(self, instance):
        self.show("HERO DATABASE",
                  "Hero information database will be added.")

    def build_guide(self, instance):
        self.show("HERO BUILD",
                  "Build and Emblem guides will be added.")

    def skins(self, instance):
        self.show("SKIN DATABASE",
                  "Skin information will be added.")

    def about(self, instance):
        self.show("ABOUT XENO",
                  "XENO MLBB TOOLS\nVersion 1.0\nPowered by Python.")

    def diamond(self, instance):
        box = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )
        amount = TextInput(
            hint_text="Diamond amount",
            input_filter="int",
            multiline=False
        )
        price = TextInput(
            hint_text="Price per diamond (Ks)",
            input_filter="int",
            multiline=False
        )
        result = Label(text="Total: 0 Ks")

        calculate = Button(
            text="CALCULATE",
            background_normal="",
            background_color=RED,
            size_hint_y=None,
            height=dp(45)
        )

        def run_calc(instance):
            try:
                total = int(amount.text) * int(price.text)
                result.text = f"Total: {total:,} Ks"
            except ValueError:
                result.text = "Enter valid numbers!"

        calculate.bind(on_press=run_calc)

        box.add_widget(amount)
        box.add_widget(price)
        box.add_widget(calculate)
        box.add_widget(result)

        Popup(
            title="DIAMOND CALCULATOR",
            content=box,
            size_hint=(0.9, 0.55)
        ).open()

    def winrate(self, instance):
        box = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )
        wins = TextInput(
            hint_text="Number of wins",
            input_filter="int",
            multiline=False
        )
        matches = TextInput(
            hint_text="Total matches",
            input_filter="int",
            multiline=False
        )
        result = Label(text="Win Rate: 0%")

        calculate = Button(
            text="CALCULATE",
            background_normal="",
            background_color=RED,
            size_hint_y=None,
            height=dp(45)
        )

        def run_calc(instance):
            try:
                w = int(wins.text)
                m = int(matches.text)
                if m <= 0 or w < 0 or w > m:
                    result.text = "Invalid numbers!"
                else:
                    result.text = f"Win Rate: {w/m*100:.2f}%"
            except ValueError:
                result.text = "Enter valid numbers!"

        calculate.bind(on_press=run_calc)
        box.add_widget(wins)
        box.add_widget(matches)
        box.add_widget(calculate)
        box.add_widget(result)

        Popup(
            title="WIN RATE CALCULATOR",
            content=box,
            size_hint=(0.9, 0.55)
        ).open()

XenoApp().run()
