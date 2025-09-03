import kivy
from kaki.app import App
from kivy.factory import Factory
from kivymd.app import MDApp
from kivy.core.window import Window
from kivy.properties import StringProperty, ListProperty, DictProperty
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import OneLineAvatarIconListItem
Window.size = (400, 620)
import os
class MainApp(App, MDApp):
    KV_FILES = {
        os.path.join(os.getcwd(),"test.kv")
    }
    CLASSES = {
        "DetailScreen":"test"
    }
    AUTORELOADER_PATHS = [
        (".",{"recursive": True})
    ]
    
    def  build_app(self):
        return Factory.DetailScreen()
if __name__ == "__main__":

    # Run the app
    MainApp().run()