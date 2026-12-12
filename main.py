from customtkinter import CTk, CTkButton, CTkEntry, CTkLabel
from termcolor import cprint
from subprocess import run as cmd

class AniPackage:
    
    def __init__(self, window: CTk) -> None:
        # Window: Main window (self.window)
        self.window = window
        self.window.geometry('300x300')
        self.window.resizable(False, False)
        self.window.wm_title('AniPackage')
        
        # Label: App name (self.app_name)
        self.app_name: CTkLabel = CTkLabel(window, text='AniPackage',
                                           font=('Helvetica bold', 24))
        self.app_name.place(relx=0.5, rely=0.2, anchor='center')
        
        # Entry: Package Entry (self.pkg_entry)
        self.pkg_entry: CTkEntry = CTkEntry(window, width=200, placeholder_text='Package name',
                                            corner_radius=5)
        self.pkg_entry.place(relx=0.5, rely=0.4, anchor='center')
        
        # Button: Install Button (self.inst_btn)
        self.inst_btn: CTkButton = CTkButton(window, text='Install',
                                             command=self.inst_func, corner_radius=5)
        self.inst_btn.place(relx=0.5, rely=0.6, anchor='center')
        
        # Button: Upgrade Pip Button (self.upgrade_pip_btn)
        self.upgrade_pip_btn: CTkButton = CTkButton(window, text='Upgrade Pip',
                                                    command=self.upgrade_pip_func, corner_radius=5)
        self.upgrade_pip_btn.place(relx=0.5, rely=0.8, anchor='center')
        
        
    def inst_func(self) -> None:
        try:
            # Run Pip Install
            cmd(f'python.exe -m pip install {self.pkg_entry.get()}', shell=True)
        except Exception as error1:
            cprint(f'Error: {error1}', 'red')
            
    def upgrade_pip_func(self) -> None:
        try:
            # Run Pip Upgrade
            cmd('python.exe -m pip install --upgrade pip', shell=True)
        except Exception as error2:
            cprint(f'Error: {error2}', 'red')
            
if __name__ == '__main__':
    app_window = CTk()
    interface = AniPackage(app_window)
    app_window.mainloop()
