import kivy
from kivy.uix.textinput import TextInput
from kivy.app import App 
from kivy.uix.label import Label 
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button


class HelloApp(App):
    clicks = 1
    def build(self):
        self.window = GridLayout()
        self.window.cols = 1
        self.button=Button(text = "Click on me")
        self.button.bind(on_press = self.click)
        self.label = Label(text = str(self.clicks))
        self.window.add_widget(self.button)
        self.window.add_widget(self.label)
        return self.window
    def click(self, instance):
        self.clicks += 1
        
        self.label.text = str(self.clicks)
 
HelloApp().run()