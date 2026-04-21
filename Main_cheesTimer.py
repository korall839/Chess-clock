from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
import time
import threading






class MyApp(App):
    def first_player(self,instance):
        self.a=1
        if self.f != 3 and self.f != 0:
            self.f=1
    def secend_player(self,instance):
        self.a=0
        if self.f != 3 and self.f != 0:
            self.f=1
    def plys60(self,instance):
        self.b.text=str(float(self.b.text)+60.0)
        self.d.text=str(float(self.d.text)+60.0)
    def minys60(self,instance):
        if self.b.text!="0.0":
            self.b.text=str(float(self.b.text)-60.0)
        if self.d.text!="0.0":
            self.d.text=str(float(self.d.text)-60.0)
    def start(self,instance):
        def timer():
            global a
            global b
            global d
            global f
            while float(self.b.text)>0 and float(self.d.text)>0:
                if self.a == 0:
                    self.b.text=str(round(float(self.b.text)-(1/10),1))
                elif self.a == 1:
                    self.d.text=str(round(float(self.d.text)-(1/10),1))
                    
                else:
                    pass
                time.sleep(0.1)
            self.f=3
        if self.f==0 or self.f==2:
            if self.f==0:
                self.go=threading.Thread(target=timer)
                self.go.start()
            self.f=1
        elif self.f==1:
            self.f=2
            self.a=2
        else:
            self.b.text="0.0"
            self.d.text="0.0"
            self.f=0
    def build(self):
        layout=FloatLayout()
        self.a=1
        self.go=0
        self.b=Button(
            text="0.0",
            pos=(0,-250),
            size_hint=(1,0.4)
        )
        c=Button(
            text="старт/стоп",
            pos=(390,1000),
            size_hint=(0.3,0.1)
        )
        self.d=Button(
            text="0.0",
            pos=(0,1500),
            size_hint=(1,0.4)
        )
        e=Button(
            text="+60",
            pos=(800,1000),
            size_hint=(0.2,0.1)
        )
        self.f=0
        g=Button(
            text="-60",
            pos=(100,1000),
            size_hint=(0.2,0.1)
        )
        self.b.bind(on_press=self.first_player)
        self.d.bind(on_press=self.secend_player)
        e.bind(on_press=self.plys60)
        g.bind(on_press=self.minys60)
        c.bind(on_press=self.start)
        layout.add_widget(self.b)
        layout.add_widget(c)
        layout.add_widget(e)
        layout.add_widget(g)
        layout.add_widget(self.d)
        return layout
MyApp().run()


























