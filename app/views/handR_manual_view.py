import customtkinter as ctk

class HandRightManualView(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Motors
        self.r_thumb_mtr = self.controller.r_thumb_mtr
        self.r_index_mtr = self.controller.r_index_mtr
        self.r_middle_mtr = self.controller.r_middle_mtr
        self.r_ring_mtr = self.controller.r_right_mtr
        self.r_pinky_mtr = self.controller.r_pinky_mtr
        self.r_wrist_mtr = self.controller.r_wrist_mtr

        # Angle Sliders

        # Right Thumb Slider
        self.r_thumb_label = ctk.CTkLabel(self, text="Right Thumb Mech")
        self.r_thumb_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_thumb_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_thumb_mtr, self.r_thumb_value, value))
        self.r_thumb_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_thumb_value = ctk.CTkLabel(self, text=f"{int(self.r_thumb_slider.get()):03d}")
        self.r_thumb_value.grid(row=1, column=1, padx=10, sticky="w")

        # Right Index Slider
        self.r_index_label = ctk.CTkLabel(self, text="Right Index Mech")
        self.r_index_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_index_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_index_mtr, self.r_index_value, value))
        self.r_index_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_index_value = ctk.CTkLabel(self, text=f"{int(self.r_index_slider.get()):03d}")
        self.r_index_value.grid(row=1, column=1, padx=10, sticky="w")

        # Right Middle Slider
        self.r_middle_label = ctk.CTkLabel(self, text="Right Middle Mech")
        self.r_middle_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_middle_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_middle_mtr, self.r_middle_value, value))
        self.r_middle_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_middle_value = ctk.CTkLabel(self, text=f"{int(self.r_thumb_slider.get()):03d}")
        self.r_middle_value.grid(row=1, column=1, padx=10, sticky="w")

        # Right Ring Slider
        self.r_ring_label = ctk.CTkLabel(self, text="Right Ring Mech")
        self.r_ring_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_ring_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_ring_mtr, self.r_wrist_value, value))
        self.r_ring_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_ring_value = ctk.CTkLabel(self, text=f"{int(self.r_ring_slider.get()):03d}")
        self.r_ring_value.grid(row=1, column=1, padx=10, sticky="w")

        # Right Pinky Slider
        self.r_pinky_label = ctk.CTkLabel(self, text="Right Pinky Mech")
        self.r_pinky_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_pinky_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_pinky_mtr, self.r_wrist_value, value))
        self.r_pinky_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_pinky_value = ctk.CTkLabel(self, text=f"{int(self.r_pinky_slider.get()):03d}")
        self.r_pinky_value.grid(row=1, column=1, padx=10, sticky="w")

        # Right Wrist Slider
        self.r_wrist_label = ctk.CTkLabel(self, text="Right Wrist Mech")
        self.r_wrist_label.grid(row=0, column=0, padx=10, sticky="ew")

        self.r_wrist_slider = ctk.CTkSlider(self, from_=0, to=180, command=lambda value: self.rot_mtr(self.r_wrist_mtr, self.r_wrist_value, value))
        self.r_wrist_slider.grid(row=1, column=0, padx=10, sticky="ew")

        self.r_wrist_value = ctk.CTkLabel(self, text=f"{int(self.r_wrist_slider.get()):03d}")
        self.r_wrist_value.grid(row=1, column=1, padx=10, sticky="w")

    def rot_mtr(self, mtr, value_display, value):
        mtr.write(value)
        value_display.configure(text=f"{int(value):03d}")