"""
Android 2008 Switcher
----------------------
A full-screen Kivy app for the Galaxy A40 that pretends to switch your
phone into an "Android 2008" look (T-Mobile G1 / Android 1.0 era) when
you tap the floating switch button.

Nothing about the real Android OS is changed - this just takes over the
whole screen with a retro-styled launcher and a few fake apps, then lets
you switch back with the same button.
"""

import time
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window

# ---- Android 1.0 (2008) color palette ----
G1_GREEN = (0.431, 0.580, 0.169, 1)
G1_BG = (0.776, 0.788, 0.729, 1)
G1_DOCK = (0.3, 0.3, 0.3, 1)
G1_TEXT = (0.05, 0.05, 0.05, 1)
G1_ICON_BG = (0.90, 0.90, 0.85, 1)

MODERN_BG = (0.07, 0.07, 0.09, 1)
MODERN_ACCENT = (0.2, 0.45, 0.95, 1)

G1_APPS = [
    "Dialer", "Contacts", "Messaging", "Browser",
    "Camera", "Maps", "Market", "Settings",
    "Alarm Clock", "Calculator", "Gmail", "YouTube",
]

MODERN_APPS = [
    "Phone", "Messages", "Camera", "Gallery",
    "Browser", "Settings", "Clock", "Calendar",
]


class BgWidget(BoxLayout):
    def __init__(self, bg_color, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*bg_color)
            self._rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)

    def _update_rect(self, *args):
        self._rect.size = self.size
        self._rect.pos = self.pos


class StatusBar(BgWidget):
    def __init__(self, bg_color, text, text_color=(1, 1, 1, 1), **kwargs):
        super().__init__(bg_color, orientation="horizontal",
                          size_hint=(1, None), height=28, **kwargs)
        self.clock_label = Label(text=text, color=text_color,
                                  font_size=14, halign="right",
                                  size_hint=(1, 1))
        self.add_widget(Label(text="", size_hint=(0.6, 1)))
        self.add_widget(self.clock_label)
        Clock.schedule_interval(self._tick, 1)

    def _tick(self, *args):
        self.clock_label.text = time.strftime("%H:%M")


class G1AppIcon(BoxLayout):
    def __init__(self, name, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        box = BgWidget(G1_ICON_BG, size_hint=(1, 0.7))
        box.add_widget(Label(text=name[:1], color=G1_TEXT, font_size=22, bold=True))
        self.add_widget(box)
        self.add_widget(Label(text=name, color=G1_TEXT, font_size=11,
                               size_hint=(1, 0.3)))


class G1HomeScreen(Screen):
    def __init__(self, switch_callback, **kwargs):
        super().__init__(**kwargs)
        root = BgWidget(G1_BG, orientation="vertical")
        root.add_widget(StatusBar(G1_GREEN, "", text_color=(1, 1, 1, 1)))

        title = Label(text="Home", color=G1_TEXT, font_size=16,
                      size_hint=(1, None), height=32, bold=True)
        root.add_widget(title)

        grid = GridLayout(cols=4, spacing=14, padding=20, size_hint=(1, 1))
        for name in G1_APPS:
            grid.add_widget(G1AppIcon(name))
        root.add_widget(grid)

        dock = BgWidget(G1_DOCK, size_hint=(1, None), height=56,
                         orientation="horizontal", padding=10, spacing=10)
        for label in ("Phone", "Contacts", "Apps", "Browser"):
            dock.add_widget(Label(text=label, color=(1, 1, 1, 1), font_size=12))
        root.add_widget(dock)

        switch_btn = Button(text="Switch back to modern Android",
                             size_hint=(1, None), height=44,
                             background_color=(0.5, 0.1, 0.1, 1),
                             color=(1, 1, 1, 1))
        switch_btn.bind(on_release=lambda *a: switch_callback())
        root.add_widget(switch_btn)

        self.add_widget(root)


class ModernAppIcon(BoxLayout):
    def __init__(self, name, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        box = BgWidget(MODERN_ACCENT, size_hint=(1, 0.7))
        box.add_widget(Label(text=name[:1], color=(1, 1, 1, 1), font_size=22, bold=True))
        self.add_widget(box)
        self.add_widget(Label(text=name, color=(0.9, 0.9, 0.9, 1), font_size=11,
                               size_hint=(1, 0.3)))


class ModernHomeScreen(Screen):
    def __init__(self, switch_callback, **kwargs):
        super().__init__(**kwargs)
        root = BgWidget(MODERN_BG, orientation="vertical")
        root.add_widget(StatusBar((0.05, 0.05, 0.07, 1), ""))

        title = Label(text="Galaxy A40", color=(1, 1, 1, 1), font_size=18,
                      size_hint=(1, None), height=40, bold=True)
        root.add_widget(title)

        grid = GridLayout(cols=4, spacing=18, padding=24, size_hint=(1, 1))
        for name in MODERN_APPS:
            grid.add_widget(ModernAppIcon(name))
        root.add_widget(grid)

        switch_btn = Button(text="Switch to Android 2008 mode",
                             size_hint=(1, None), height=48,
                             background_color=MODERN_ACCENT,
                             color=(1, 1, 1, 1), font_size=16)
        switch_btn.bind(on_release=lambda *a: switch_callback())
        root.add_widget(switch_btn)

        self.add_widget(root)


class SwitcherApp(App):
    def build(self):
        Window.clearcolor = MODERN_BG
        self.sm = ScreenManager(transition=NoTransition())
        modern = ModernHomeScreen(switch_callback=self.go_2008, name="modern")
        retro = G1HomeScreen(switch_callback=self.go_modern, name="retro")
        self.sm.add_widget(modern)
        self.sm.add_widget(retro)
        self.sm.current = "modern"
        return self.sm

    def go_2008(self):
        self.sm.current = "retro"

    def go_modern(self):
        self.sm.current = "modern"


if __name__ == "__main__":
    SwitcherApp().run()
