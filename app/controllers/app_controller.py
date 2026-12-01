import customtkinter as ctk
import pyfirmata2

from app.views.home_view import HomeView

class AppController:
    def __init__(self):
        self.app = ctk.CTk()
        # self.app.attributes('-fullscreen', True)
        self.app.geometry("1280x720")
        self.app.title('Big Boom InMoov')
        self.app.bind('<Escape>', lambda event: self.app.destroy())

        self.board = pyfirmata2.Arduino('COM3')

        # Right Hand Motors
        self.r_thumb_mtr = self.board.get_pin('d:2:s')
        self.r_index_mtr = self.board.get_pin('d:3:s')
        self.r_middle_mtr = self.board.get_pin('d:4:s')
        self.r_ring_mtr = self.board.get_pin('d:5:s')
        self.r_pinky_mtr = self.board.get_pin('d:6:s')
        self.r_wrist_mtr = self.board.get_pin('d:7:s')

        #Right Arm Motors (Omoplate = Shoulderblade)
        self.r_bicep_mtr = self.board.get_pin('d:8:s')
        self.r_rotate_mtr = self.board.get_pin('d:9:s')
        self.r_shoulder_mtr = self.board.get_pin('d:10:s')
        self.r_omoplate_mtr = self.board.get_pin('d:11:s')

        # Head Motors
        self.neckY_mtr = self.board.get_pin('d:12:s')
        self.neckX_mtr = self.board.get_pin('d:13:s')

        # # Eye/Mouth Motors
        # self.eyeX_mtr = self.board.get_pin('d:22:s')
        # self.eyeY_mtr = self.board.get_pin('d:24:s')
        # self.mouth_mtr = self.board.get_pin('d:26:s')

        # # Stomach Motors
        # self.topstom_mtr = self.board.get_pin('d:27:s')
        # self.midstom_mtr = self.board.get_pin('d:28:s')
        # self.lowstom_mtr = self.board.get_pin('d:29:s')

        self.show_home()

    def show_home(self):
        self.home_view = HomeView(self.app, self)
        self.home_view.pack(fill="both", expand=True)

    def run(self):
        self.app.mainloop()