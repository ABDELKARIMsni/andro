from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label


class AdditionApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.num1_input = TextInput(hint_text="Enter first number", input_filter='float')
        self.num2_input = TextInput(hint_text="Enter second number", input_filter='float')
        self.result_label = Label(text="Result will appear here")

        add_button = Button(text="Add Numbers")
        add_button.bind(on_press=self.calculate_sum)

        self.layout.add_widget(self.num1_input)
        self.layout.add_widget(self.num2_input)
        self.layout.add_widget(add_button)
        self.layout.add_widget(self.result_label)

        return self.layout

    def calculate_sum(self, instance):
        try:
            n1 = float(self.num1_input.text)
            n2 = float(self.num2_input.text)
            result = n1 + n2
            self.result_label.text = f"Result: {result}"
        except ValueError:
            self.result_label.text = "Please enter valid numbers"


if __name__ == "__main__":
    AdditionApp().run()
