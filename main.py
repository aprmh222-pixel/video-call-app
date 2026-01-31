from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.camera import Camera
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

class VideoCallApp(App):
    def build(self):
        self.title = "تطبيق مكالمات الفيديو"
        Window.clearcolor = get_color_from_hex("#1E1E2E")

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        title = Label(
            text="📹 مكالمة فيديو (تجربة)",
            font_size="22sp",
            size_hint=(1, 0.1)
        )

        self.camera = Camera(
            play=False,
            resolution=(640, 480),
            size_hint=(1, 0.8)
        )

        btn = Button(
            text="تشغيل / إيقاف الكاميرا",
            size_hint=(1, 0.1),
            background_color=get_color_from_hex("#4CAF50")
        )
        btn.bind(on_press=self.toggle_camera)

        layout.add_widget(title)
        layout.add_widget(self.camera)
        layout.add_widget(btn)

        return layout

    def toggle_camera(self, instance):
        self.camera.play = not self.camera.play

if __name__ == "__main__":
    VideoCallApp().run()
