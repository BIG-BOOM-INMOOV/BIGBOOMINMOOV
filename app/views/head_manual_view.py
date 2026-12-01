import customtkinter as ctk

class HeadManualView(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Motors
        self.neckX_mtr = self.controller.neckX_mtr
        self.neckY_mtr = self.controller.neckY_mtr
        # self.mouth_mtr = self.controller.mouth_mtr

        # Angle Sliders

        # Neck X Slider
        self.neckX_label = ctk.CTkLabel(self, text="Neck X Mech")
        self.neckX_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.neckX_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.neckX_mtr, self.neckX_value, value))
        self.neckX_slider.set(90)
        self.neckX_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.neckX_value = ctk.CTkLabel(self, text=f"{int(self.neckX_slider.get()):03d}")
        self.neckX_value.grid(row=1, column=1, padx=10, sticky="w")

        # Neck Y Slider
        self.neckY_label = ctk.CTkLabel(self, text="Neck Y Mech")
        self.neckY_label.grid(row=2, column=0, padx=10, sticky="ew")

        self.neckY_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.neckY_mtr, self.neckY_value, value))
        self.neckY_slider.set(90)
        self.neckY_slider.grid(row=3, column=0, padx=10, sticky="ew")

        self.neckY_value = ctk.CTkLabel(self, text=f"{int(self.neckY_slider.get()):03d}")
        self.neckY_value.grid(row=3, column=1, padx=10, sticky="w")

        # Mouth Slider
        # self.mouth_label = ctk.CTkLabel(self, text="Mouth Head Mech")
        # self.mouth_label.grid(row=4, column=0, padx=10, sticky="ew")

        # self.mouth_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.mouth_mtr, self.mouth_value, value)
        # self.mouth_slider.set(90)
        # self.mouth_slider.grid(row=5, column=0, padx=10, sticky="ew")

        # self.mouth_value = ctk.CTkLabel(self, text=f"{int(self.mouth_slider.get()):03d}")
        # self.mouth_value.grid(row=5, column=1, padx=10, sticky="w")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)

    def rot_mtr(self, mtr, value_display, value):
        mtr.write(value)
        value_display.configure(text=f"{int(value):03d}")