from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.config import Config
from kivy.clock import Clock
import pyautogui as gui
import pyperclip
import sys
import os


def resource_path_for_music(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
        # print('it was MEIPASS...')
    except Exception:
        base_path = os.path.abspath(".")

    # print(os.path.join(base_path, relative_path))

    return os.path.join(base_path, relative_path)

music_on_background = SoundLoader.load(resource_path_for_music('sound/murder_in_my_mind.ogg'))
music_on_background.play()
music_on_background.volume = 1


Config.set('input', 'mouse', 'mouse,multitouch_on_demand')    # removing red dots (right click) on windows

gui.FAILSAFE = True    # move cursor to x0 y0 position to stop process

class spam_machineApp(App):
    def build(self):

        Window.bind(width=self.update_text_size)
        Window.bind(height=self.update_text_size)

        self.text_size_main = (Window.width / 28)
        self.text_size_tw = (Window.width / 40)
        self.text_size_fif = (Window.width / 52)
        self.text_size_th = (Window.width / 62)
        self.text_size_ts = (Window.width / 30)
        self.text_size_fo = (Window.width / 20)


        Window.bind(on_key_down = self.disable_keys)

        self.counter_ty = 0    # counter for start button function in autotyper window
        self.wrong_d_window = 1    # where wrong_data_label is (on which window)
        self.count_on_window = 1

        self.main_layout = FloatLayout() #main background

        ##### menu window #####
        self.menu_window = FloatLayout()
        self.text_app_name_on_menu_window_label = Label(text ='spam machine',
                                                        color = (1, 0, .42, 1),
                                                        font_size = self.text_size_main,
                                                        size_hint=(.3, .1),
                                                        pos_hint={'x': 0, 'y': .9})
        self.hi_there_text_menu_window_label = Label(text = 'hi there, dear spammer !!!',
                                                  color = (1, 0, .42, 1),
                                                  font_size=self.text_size_main,
                                                  size_hint=(.45, .1),
                                                  pos_hint={'x': .01, 'y': .8})
        self.select_mode_text_menu_window_label = Label(text = 'select mode:',
                                                  color = (1, 0, .42, 1),
                                                  font_size=self.text_size_fo,
                                                  size_hint=(1, .1),
                                                  pos_hint={'x': 0, 'y': .7})
        self.open_autoclicker_mouse_button = Button(text = 'using mouse\n\n\n\n\nautoclicker',
                                                  background_normal = self.resource_path('img/mouse_click.png'),
                                                  background_down = self.resource_path('img/mouse_click_pressed.png'),
                                                  color = (1, 1, 1, 1),
                                                  font_size=self.text_size_main,
                                                  size_hint=(.4, .5),
                                                  pos_hint={'x': .05, 'y':.1},
                                                  halign='center',
                                                  on_release = self.open_autoclicker_window)
        self.open_autotyper_keyboard_button = Button(text = 'using keyboard\n\n\n\n\nautotyper',
                                                  background_normal=self.resource_path('img/keyboard.png'),
                                                  background_down=self.resource_path('img/keyboard_pressed.png'),
                                                  color = (1, 1, 1, 1),
                                                  font_size=self.text_size_main,
                                                  size_hint=(.4, .5),
                                                  pos_hint={'x': .55, 'y':.1},
                                                  halign='center',
                                                  on_release = self.open_autotyper_window)
        self.wrong_data_label = Label(text ='Wrong data entered ;(',
                                                    color = (1, 0, 0, 1),
                                                    font_size = self.text_size_main,
                                                    size_hint=(.6, .1),
                                                    pos_hint={'x': 0, 'y': 0},
                                                    bold=1)
        self.menu_window.add_widget(self.text_app_name_on_menu_window_label)
        self.menu_window.add_widget(self.hi_there_text_menu_window_label)
        self.menu_window.add_widget(self.select_mode_text_menu_window_label)
        self.menu_window.add_widget(self.open_autoclicker_mouse_button)
        self.menu_window.add_widget(self.open_autotyper_keyboard_button)
        #######################

        ##### autoclicker window #####
        self.autoclicker_window = FloatLayout()
        self.back_button_autoclicker_window = Button(text = '< back',
                                                  background_color=(.8, .8, .8, 1),
                                                  color = (0, 0, 0, 1),
                                                  font_size=self.text_size_fif,
                                                  size_hint=(.1, .08),
                                                  pos_hint={'x': .02, 'y':.9},
                                                  bold = 1,
                                                  on_release = self.back_to_menu_window)
        self.spam_machine_text_autoclicker_window_label = Label(text ='spam machine',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .15, 'y': .89})
        self.count_of_clicks_autoclicker_window_label = Label(text ='number of clicks:',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .35, 'y': .8})
        self.click_delay_autoclicker_window_label = Label(text ='click delay (in seconds):',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .3, 'y': .7})
        self.count_of_clicks_autoclicker_window_textinput = TextInput(text ='10',
                                                                font_size = self.text_size_main,
                                                                size_hint=(.25, .1),
                                                                pos_hint={'x': .7, 'y': .8},
                                                                background_color = (1, .7, .6, 1),
                                                                foreground_color = (0, 0, 0, 1),
                                                                cursor_color = (0, 0, 0, 1),
                                                                multiline = False)
        self.click_delay_autoclicker_window_textinput = TextInput(text ='0.5',
                                                                font_size = self.text_size_main,
                                                                size_hint=(.2, .1),
                                                                pos_hint={'x': .75, 'y': .7},
                                                                background_color=(1, .7, .6, 1),
                                                                foreground_color=(0, 0, 0, 1),
                                                                cursor_color=(0, 0, 0, 1),
                                                                multiline=False)
        self.start_button_autoclicker_window = Button(text = 'START !',
                                                  background_color = (0, 2, 0, 1),
                                                  color = (0, 0, 0, 1),
                                                  font_size = self.text_size_main,
                                                  size_hint=(.25, .1),
                                                  pos_hint={'x': .05, 'y':.3},
                                                  bold = 1,
                                                  on_release = self.start_autoclicker)
        self.stop_autoclicker_window_label = Label(text = "!!! To forcefully terminate the program: quickly move the mouse\nto the top left corner of the screen. (x:0 y:0 position) !!!",
                                                                color = (1, 0, 0, 1),
                                                                font_size = self.text_size_ts,
                                                                size_hint=(1, .2),
                                                                pos_hint={'x': 0, 'y': 0})
        self.pointer_autoclicker_window_image = Image(source=self.resource_path('img/pointer.png'),
                                                    size_hint=(.15, .1),
                                                    pos_hint={'x': 0, 'y': .5},
                                                    allow_stretch = True,
                                                    keep_ratio = False)
        self.click_here_pos_autoclicker_window_label = Label(text ='mouse click will be here',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_tw,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .05, 'y': .55})
        self.drag_window_autoclicker_window_label = Label(text ='drag or resize this window to adjust the click location',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_tw,
                                                                size_hint=(.55, .1),
                                                                pos_hint={'x': .1, 'y': .45})
        self.count_of_typed_text_label = Label(text='clicked: 0',
                                      color=(1, 1, 1, 1),
                                      font_size=self.text_size_main,
                                      size_hint=(.6, .1),
                                      pos_hint={'x': 0, 'y': 0})
        for x in [
            self.back_button_autoclicker_window,
            self.spam_machine_text_autoclicker_window_label,
            self.count_of_clicks_autoclicker_window_label,
            self.click_delay_autoclicker_window_label,
            self.count_of_clicks_autoclicker_window_textinput,
            self.click_delay_autoclicker_window_textinput,
            self.start_button_autoclicker_window,
            self.stop_autoclicker_window_label,
            self.pointer_autoclicker_window_image,
            self.click_here_pos_autoclicker_window_label,
            self.drag_window_autoclicker_window_label,
        ]:
            self.autoclicker_window.add_widget(x)
        #######################


        ##### autotyper window #####
        self.autotyper_window = FloatLayout()
        self.back_button_autotyper_window = Button(text = '< back',
                                                  background_color=(.8, .8, .8, 1),
                                                  color = (0, 0, 0, 1),
                                                  font_size=self.text_size_fif,
                                                  size_hint=(.1, .08),
                                                  pos_hint={'x': .02, 'y':.9},
                                                  bold = 1,
                                                  on_release = self.back_to_menu_window)
        self.spam_machine_text_autotyper_window_label = Label(text ='spam machine',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .15, 'y': .9})
        self.autotype_mode_autotyper_window_label = Label(text ='autotyper mode',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .5, 'y': .9})
        self.time_to_wait_autotyper_window_label = Label(text ='time to wait before start (in seconds):',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.5, .1),
                                                                pos_hint={'x': .15, 'y': .8})
        self.text_to_type_autotyper_window_label = Label(text ='text to write:',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.5, .1),
                                                                pos_hint={'x': .23, 'y': .7})
        self.separator_autotyper_window_label = Label(text ='separator after written text:',
                                                                color = (1, 0, .42, 1),
                                                                font_size = self.text_size_main,
                                                                size_hint=(.5, .1),
                                                                pos_hint={'x': .1, 'y': .6})
        self.red_info_about_enter_autotyper_window_label = Label(text ="(to send message on TG or other platforms - type 'ENTER' here)",
                                                                color = (1, 0, 0, 1),
                                                                font_size = self.text_size_fif,
                                                                size_hint=(.5, .03),
                                                                pos_hint={'x': .08, 'y': .58})
        self.count_of_copies_autotyper_window_label = Label(text='number of copies:',
                                             color=(1, 0, .42, 1),
                                             font_size=self.text_size_main,
                                             size_hint=(.5, .1),
                                             pos_hint={'x': .2, 'y': .43})
        self.time_delay_autotyper_window_label = Label(text='time delay (in seconds):',
                                             color=(1, 0, .42, 1),
                                             font_size=self.text_size_main,
                                             size_hint=(.4, .1),
                                             pos_hint={'x': .2, 'y': .33})
        self.stop_autotyper_window_label = Label(text = "!!! To forcefully terminate the program: quickly move the mouse\nto the top left corner of the screen. (x:0 y:0 position) !!!",
                                                                color = (1, 0, 0, 1),
                                                                font_size = self.text_size_tw,
                                                                size_hint=(1, .1),
                                                                pos_hint={'x': 0, 'y': 0})
        self.time_to_wait_autotyper_window_textinput = TextInput(text ='10',
                                                                font_size = self.text_size_main,
                                                                size_hint=(.2, .1),
                                                                pos_hint={'x': .75, 'y': .8},
                                                                background_color=(1, .7, .6, 1),
                                                                foreground_color=(0, 0, 0, 1),
                                                                cursor_color=(0, 0, 0, 1),
                                                                multiline=False)
        self.text_to_type_autotyper_window_textinput = TextInput(text ='some text',
                                                                font_size = self.text_size_main,
                                                                size_hint=(.3, .1),
                                                                pos_hint={'x': .65, 'y': .7},
                                                                background_color=(1, .7, .6, 1),
                                                                foreground_color=(0, 0, 0, 1),
                                                                cursor_color=(0, 0, 0, 1),
                                                                multiline=False)
        self.separator_autotyper_window_textinput = TextInput(text="'ENTER'",
                                                     font_size=self.text_size_main,
                                                     size_hint=(.3, .1),
                                                     pos_hint={'x': .65, 'y': .6},
                                                     background_color=(1, .7, .6, 1),
                                                     foreground_color=(0, 0, 0, 1),
                                                     cursor_color=(0, 0, 0, 1),
                                                     multiline=False)
        self.count_of_copies_autotyper_window_textinput = TextInput(text='10',
                                                     font_size=self.text_size_main,
                                                     size_hint=(.3, .1),
                                                     pos_hint={'x': .65, 'y': .43},
                                                     background_color=(1, .7, .6, 1),
                                                     foreground_color=(0, 0, 0, 1),
                                                     cursor_color=(0, 0, 0, 1),
                                                     multiline=False)
        self.time_delay_autotyper_window_textinput = TextInput(text='0.5',
                                                     font_size=self.text_size_main,
                                                     size_hint=(.2, .1),
                                                     pos_hint={'x': .65, 'y': .33},
                                                     background_color=(1, .7, .6, 1),
                                                     foreground_color=(0, 0, 0, 1),
                                                     cursor_color=(0, 0, 0, 1),
                                                     multiline=False)
        self.red_frame_autotyper_window_image = Image(source=self.resource_path('img/red_frame.png'),
                                                    size_hint=(.65, .2),
                                                    pos_hint={'x': .01, 'y': .1},
                                                    allow_stretch = True,
                                                    keep_ratio = False)
        self.text_in_red_frame_autotyper_window_label = Label(text = "How to use autotyper: Press the 'START' button\n(the autotyper will wait for 10 seconds before starting to type).\nAfter pressing 'START', move the cursor to the location where you want to type the text.\nWait a few seconds, and the text will be typed automatically.",
                                                                color = (1, 1, 1, 1),
                                                                font_size = self.text_size_th,
                                                                size_hint=(.6, .2),
                                                                pos_hint={'x': .03, 'y': .1})
        self.start_button_autotyper_window = Button(text ="I've read this white\ntext in red frame -->",
                                                    background_color = (0, 2, 0, 1),
                                                    color = (0, 0, 0, 1),
                                                    font_size = self.text_size_tw,
                                                    size_hint=(.3, .15),
                                                    pos_hint={'x': .68, 'y':.1},
                                                    bold = 1,
                                                    on_release = self.confirmation_on_autotyper)
        for item in [
            self.back_button_autotyper_window,
            self.spam_machine_text_autotyper_window_label,
            self.autotype_mode_autotyper_window_label,
            self.time_to_wait_autotyper_window_label,
            self.text_to_type_autotyper_window_label,
            self.separator_autotyper_window_label,
            self.red_info_about_enter_autotyper_window_label,
            self.count_of_copies_autotyper_window_label,
            self.time_delay_autotyper_window_label,
            self.stop_autotyper_window_label,
            self.time_to_wait_autotyper_window_textinput,
            self.text_to_type_autotyper_window_textinput,
            self.separator_autotyper_window_textinput,
            self.count_of_copies_autotyper_window_textinput,
            self.time_delay_autotyper_window_textinput,
            self.red_frame_autotyper_window_image,
            self.text_in_red_frame_autotyper_window_label,
            self.start_button_autotyper_window
        ]:
            self.autotyper_window.add_widget(item)
        #######################

        self.main_layout.add_widget(self.menu_window)
        #self.main_layout.add_widget(self.autoclicker_window)
        #self.main_layout.add_widget(self.autotyper_window)
        return self.main_layout


    def open_autoclicker_window(self, instance):
        self.main_layout.remove_widget(self.menu_window)
        self.main_layout.add_widget(self.autoclicker_window)

    def open_autotyper_window(self, instance):
        self.main_layout.remove_widget(self.menu_window)
        self.main_layout.add_widget(self.autotyper_window)

    def back_to_menu_window(self, instance):
        self.main_layout.remove_widget(self.autoclicker_window)
        self.main_layout.remove_widget(self.autotyper_window)
        self.main_layout.add_widget(self.menu_window)

    def start_autoclicker(self, instance):
        try:
            self.number_of_clicks_cli = int(float(str(self.count_of_clicks_autoclicker_window_textinput.text).replace(' ','')))
            self.count_of_clicks_autoclicker_window_textinput.text = str(self.number_of_clicks_cli)

            self.click_delay_cli = float((self.click_delay_autoclicker_window_textinput.text).replace(',','.').replace(' ',''))

            self.testing_if_int = (self.number_of_clicks_cli / 1)
            self.testing_if_int = (self.click_delay_cli / 1)
            ###
            self.pos_x_cli = Window.left - 15
            self.pos_y_cli = Window.top + (Window.height / 2) - (self.pointer_autoclicker_window_image.height / 2)
            Clock.schedule_interval(self.clicking, self.click_delay_cli)
            self.counter_cli = 0
            self.start_button_autoclicker_window.disabled = 1
            self.start_button_autoclicker_window.background_color = (.8, .8, .8, 1)
            self.start_button_autoclicker_window.text = 'STARTED !'
            try:
                self.autoclicker_window.remove_widget(self.wrong_data_label)
            except:
                pass

            self.count_of_typed_text_cli = 0
            self.count_on_window = 1
            try:
                self.autoclicker_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.count_of_typed_text_label)
                self.autoclicker_window.add_widget(self.count_of_typed_text_label)
                self.count_of_typed_text_label.text = 'clicked: 0'
                self.count_of_typed_text_label.pos_hint={'x': .35, 'y': .3}
                self.count_of_typed_text_label.font_size = self.text_size_main
            except:
                pass
        except:
            try:
                self.autoclicker_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.wrong_data_label)
                self.autoclicker_window.add_widget(self.wrong_data_label)
                self.wrong_data_label.pos_hint={'x': .35, 'y': .3}
                self.wrong_data_label.font_size = self.text_size_main
                self.wrong_d_window = 1
            except:
                pass

    def clicking(self, instance):
        gui.click(self.pos_x_cli, self.pos_y_cli)
        self.counter_cli += 1
        self.count_of_typed_text_cli += 1
        self.count_of_typed_text_label.text = 'clicked: ' + str(self.count_of_typed_text_cli)

        if self.counter_cli == self.number_of_clicks_cli:
            Clock.unschedule(self.clicking)
            self.start_button_autoclicker_window.disabled = 0
            self.start_button_autoclicker_window.background_color = (0, 2, 0, 1)
            self.start_button_autoclicker_window.text = 'START !'

    def confirmation_on_autotyper(self, instance):
        try:
            self.time_to_wait_before_start_ty = float((self.time_to_wait_autotyper_window_textinput.text).replace(',','.').replace(' ',''))
            self.text_to_write_ty = str(self.text_to_type_autotyper_window_textinput.text)
            self.separator_ty = str(self.separator_autotyper_window_textinput.text)
            self.number_of_copies_ty = int(float(str(self.count_of_copies_autotyper_window_textinput.text).replace(' ','')))
            self.count_of_copies_autotyper_window_textinput.text = str(self.number_of_copies_ty)
            self.time_delay_ty = float((self.time_delay_autotyper_window_textinput.text).replace(',','.').replace(' ',''))

            self.testing_if_int = (self.time_to_wait_before_start_ty / 1)
            self.testing_if_int = (self.number_of_copies_ty / 1)
            self.testing_if_int = (self.time_delay_ty / 1)

            self.count_on_window = 2
            self.count_of_typed_text_ty = 0

            try:
                self.autoclicker_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.wrong_data_label)
                self.autotyper_window.add_widget(self.count_of_typed_text_label)
                self.count_of_typed_text_label.text = 'clicked: 0'
                self.count_of_typed_text_label.pos_hint={'x': .52, 'y': .24}
                self.count_of_typed_text_label.font_size = self.text_size_tw
            except:
                pass


            try:
                self.autotyper_window.remove_widget(self.wrong_data_label)
            except:
                pass

            if self.counter_ty == 0:
                self.start_button_autotyper_window.text = 'START !'
                self.start_button_autotyper_window.font_size = self.text_size_main
                self.counter_ty += 1
            else:
                Clock.schedule_once(self.click_on_screen_and_start_typing, self.time_to_wait_before_start_ty)
                self.start_button_autotyper_window.disabled = 1
                self.start_button_autotyper_window.background_color = (.8, .8, .8, 1)
                self.start_button_autotyper_window.text = 'STARTED !'
        except:
            try:
                self.autoclicker_window.remove_widget(self.wrong_data_label)
                self.autoclicker_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.remove_widget(self.count_of_typed_text_label)
                self.autotyper_window.add_widget(self.wrong_data_label)
                self.wrong_data_label.pos_hint={'x': .52, 'y': .24}
                self.wrong_data_label.font_size = self.text_size_tw
                self.wrong_d_window = 2
            except:
                pass

    def click_on_screen_and_start_typing(self, instance):
        self.counter_for_number_of_printed_texts_ty = 0
        self.mouse_pos_x_ty, self.mouse_pos_y_ty = gui.position()
        gui.click(self.mouse_pos_x_ty, self.mouse_pos_y_ty)
        Clock.schedule_interval(self.typing, self.time_delay_ty)

    def typing(self, instance):
        #gui.typewrite(self.text_to_write_ty, 0.01)
        pyperclip.copy(self.text_to_write_ty)
        gui.hotkey('ctrl', 'v')
        if self.separator_ty == "'ENTER'":
            gui.press('enter')
        else:
            #gui.typewrite(self.separator_ty, 0.01)
            pyperclip.copy(self.separator_ty)
            gui.hotkey('ctrl', 'v')
        self.counter_for_number_of_printed_texts_ty += 1
        self.count_of_typed_text_ty += 1
        self.count_of_typed_text_label.text = 'clicked: ' + str(self.count_of_typed_text_ty)
        if self.counter_for_number_of_printed_texts_ty == self.number_of_copies_ty:
            Clock.unschedule(self.typing)
            self.start_button_autotyper_window.disabled = 0
            self.start_button_autotyper_window.background_color = (0, 2, 0, 1)
            self.start_button_autotyper_window.text = 'START !'

    def disable_keys(self, instance, keyboard, keycode, text, modifiers):
        if keycode == 41 or keycode == 58:
            return True

    def update_text_size(self, instance, x):
        self.text_size_main = (Window.width / 28)
        self.text_size_tw = (Window.width / 40)
        self.text_size_fif = (Window.width / 52)
        self.text_size_th = (Window.width / 62)
        self.text_size_ts = (Window.width / 30)
        self.text_size_fo = (Window.width / 20)

        for text_label in [
            self.time_to_wait_autotyper_window_label,
            self.text_to_type_autotyper_window_label,
            self.separator_autotyper_window_label,
            self.count_of_copies_autotyper_window_label,
            self.time_delay_autotyper_window_label,
            self.time_to_wait_autotyper_window_textinput,
            self.text_to_type_autotyper_window_textinput,
            self.separator_autotyper_window_textinput,
            self.count_of_copies_autotyper_window_textinput,
            self.time_delay_autotyper_window_textinput,

            self.text_app_name_on_menu_window_label,
            self.hi_there_text_menu_window_label,
            self.open_autoclicker_mouse_button,
            self.open_autotyper_keyboard_button,
            self.spam_machine_text_autoclicker_window_label,
            self.count_of_clicks_autoclicker_window_label,
            self.click_delay_autoclicker_window_label,
            self.count_of_clicks_autoclicker_window_textinput,
            self.click_delay_autoclicker_window_textinput,
            self.start_button_autoclicker_window,
            self.spam_machine_text_autotyper_window_label,
            self.autotype_mode_autotyper_window_label
        ]:
            text_label.font_size = self.text_size_main
        if self.counter_ty == 0:
            self.start_button_autotyper_window.font_size = self.text_size_tw
        else:
            self.start_button_autotyper_window.font_size = self.text_size_main

        for text_label_tw in [
            self.click_here_pos_autoclicker_window_label,
            self.drag_window_autoclicker_window_label,
            self.stop_autotyper_window_label,
        ]:
            text_label_tw.font_size = self.text_size_tw

        for text_label_fif in [
            self.back_button_autoclicker_window,
            self.back_button_autotyper_window,
            self.red_info_about_enter_autotyper_window_label
        ]:
            text_label_fif.font_size = self.text_size_fif

        self.text_in_red_frame_autotyper_window_label.font_size = self.text_size_th
        self.stop_autoclicker_window_label.font_size = self.text_size_ts
        self.select_mode_text_menu_window_label.font_size = self.text_size_fo

        if self.wrong_d_window == 1:
            self.wrong_data_label.font_size = self.text_size_main
        else:
            self.wrong_data_label.font_size = self.text_size_tw

        if self.count_on_window == 1:
            self.count_of_typed_text_label.font_size = self.text_size_main
        else:
            self.count_of_typed_text_label.font_size = self.text_size_tw


        if Window.height <= 400:
            self.open_autoclicker_mouse_button.text = 'using mouse\n\n\nautoclicker'
            self.open_autotyper_keyboard_button.text = 'using keyboard\n\n\nautotyper'
        else:
            self.open_autoclicker_mouse_button.text = 'using mouse\n\n\n\n\nautoclicker'
            self.open_autotyper_keyboard_button.text = 'using keyboard\n\n\n\n\nautotyper'




    def resource_path(self, relative_path):
        """ Get absolute path to resource, works for dev and for PyInstaller """
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
            #print('it was MEIPASS...')
        except Exception:
            base_path = os.path.abspath(".")
            #print('lol')
            #print(base_path)

        #print(os.path.join(base_path, relative_path))

        return os.path.join(base_path, relative_path)









spam_machineApp().run()



