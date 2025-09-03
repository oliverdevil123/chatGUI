from kivymd.uix.chip.chip import MDIcon
from kivymd.uix.backdrop.backdrop import MDBoxLayout
from kivy.uix.image import Image as KivyImage
from kivy.uix.filechooser import FileChooserIconView
from kivy.properties import StringProperty,BooleanProperty
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton

from kivymd.uix.dialog import MDDialog
from kivy.core.window import Window
class ChatBubble(MDBoxLayout):
    text = StringProperty("")
    is_user = BooleanProperty(False)
class DetailScreen(MDScreen):
    dialog = None
    def add_message(self, text, is_user):
        line = MDBoxLayout(
            size_hint_y=None,
            height=40,
            padding=(0,0,0,0)
        )
        bubble = ChatBubble(text =text, is_user = is_user)
        bubble.width = Window.width * 0.7 
        icon = MDIcon(icon = "android", halign="center", font_size="30sp")
        if is_user:
            line.add_widget(MDBoxLayout())
            line.add_widget(bubble)
        else:
            line.add_widget(icon)
            line.add_widget(bubble)
            line.add_widget(MDBoxLayout())
        self.ids.chat_list.add_widget(line)
    def send_message(self):
        msg = self.ids.message_field.text.strip()
        if msg:
            self.add_message(msg,is_user=True)
            self.ids.message_field.text = ""
            self.add_message(msg,is_user=False)
    def choose_image(self):
        if not self.dialog:
            chooser = FileChooserIconView()
            self.dialog = MDDialog(
                title="chọn ảnh",
                type = "custom",
                content_cls=chooser,
                buttons=[MDRaisedButton(text = "Đóng",on_release=lambda x: self.dialog.dismiss())]
            )
            chooser.bind(on_submit = self.load_image)
        self.dialog.open()
    def load_image(self, chooser, selection, touch):
        if selection:
            path = selection[0]
            img = KivyImage(source =path, size_hint_y=None, height =200)
            self.add_message("[ảnh đã chọn]", is_user= True)
            self.ids.chat_list.add_widget(img)
        self.dialog.dismiss()


            