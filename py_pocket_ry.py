"""
Py Pocket Ry: Pixel Coder Desktop Buddy (ADHD Focus Coach)
Ryan J. Gautreaux. MIT License.
8-bit human coder that sits on your screen and checks in every 5 minutes.
Run: python py_pocket_ry.py  (or pythonw py_pocket_ry.py for no console on Windows)
Drag to move. Right-click to quit. Click to dismiss message.
"""

import tkinter as tk
import random
import math
import time

class PixelAgent:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.95)
        self.root.configure(bg='#0d1117')

        self.size = 112
        self.pixel = 7
        self.grid = 16

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f'{self.size}x{self.size}+{sw - self.size - 16}+{sh - self.size - 50}')

        self.canvas = tk.Canvas(self.root, width=self.size, height=self.size,
                                bg='#0d1117', highlightthickness=0)
        self.canvas.pack()

        self.frame = 0
        self.state = 'idle'
        self.state_timer = 0
        self.blink_timer = 0
        self.is_blinking = False
        self.bounce_y = 0

        self.msg_window = None
        self.msg_interval = 300000  # 5 minutes

        self._drag_x = 0
        self._drag_y = 0
        self.canvas.bind('<Button-1>', self._on_click)
        self.canvas.bind('<B1-Motion>', self._do_drag)
        self.canvas.bind('<Button-3>', lambda e: self.root.destroy())

        self.messages = {
            'focus': [
                "What's the ONE thing\nyou're working on right now?",
                "Pick one task.\nJust one. Start there.",
                "Are you still on\nthe thing you started?",
                "Gently refocus.\nWhat were you doing\nbefore the detour?",
                "Task-switch check:\nDid you finish the last\nthing or just drift?",
                "Write down what you're\ndoing RIGHT NOW so you\ncan find your way back.",
                "Pause. Are you doing\nwhat you planned, or\nsomething else entirely?",
                "If you're stuck, break\nit into a smaller piece.\nWhat's the tiniest step?",
                "Set a 15-min timer.\nSprint on one thing. Go.",
                "Close the tabs you\ndon't need right now.\nYes, those ones.",
                "Brain wants to switch?\nWrite the new idea down\nand come back to it later.",
                "You've been scrolling.\nThat's ok. Now pivot\nback to the task.",
            ],
            'body': [
                "Drink some water.\nRight now. Seriously.",
                "Stand up and stretch\nfor 30 seconds.\nYour back will thank you.",
                "20-20-20 rule: look at\nsomething 20 feet away\nfor 20 seconds.",
                "3 deep breaths.\nIn for 4. Out for 6.\nDo it now.",
                "Unclench your jaw.\nDrop your shoulders.\nUnfurl your fists.",
                "When did you last eat?\nLow fuel = scattered brain.",
                "Walk around for 2 min.\nMovement literally resets\nyour prefrontal cortex.",
                "How's your posture?\nSit up. Feet flat.\nScreen at eye level.",
                "Bathroom break?\nDon't ignore body signals\njust because you're locked in.",
                "Staring at the screen\nbut not reading it?\nThat's a break signal.",
            ],
            'emotional': [
                "You're doing better\nthan you think you are.",
                "ADHD is hard mode.\nYou're still here\ngrinding. That counts.",
                "Name one thing you\ndid today. That's a win.\nSay it out loud.",
                "Feeling overwhelmed?\nPick the smallest\npossible next step.",
                "You don't have to\nfinish everything today.\nJust make progress.",
                "Hyperfocus is a\nsuperpower. But remember\nto come up for air.",
                "Progress over\nperfection. Ship it.",
                "Your brain works\ndifferently, not wrong.\nThat's facts.",
                "Struggling doesn't\nmean failing. It means\nyou're in the arena.",
                "Forgive the last\nhour if it wasn't\nproductive. Start fresh now.",
                "You're not lazy.\nYou have a dopamine\nregulation difference.",
                "Comparing yourself to\nneurotypical timelines\nis an unfair metric.",
            ],
            'systems': [
                "Check your to-do list.\nOr make one right now.\n3 items MAX.",
                "Set a timer for\nyour current task.\nDeadlines help ADHD brains.",
                "Phone face-down.\nNotifications off.\nJust for 20 minutes.",
                "Before you switch tasks:\nwrite a sticky note of\nwhere you left off.",
                "Done something? Check\nit off the list.\nThat dopamine hit is real.",
                "Pomodoro check:\n25 min work, 5 min break.\nRespect the break part.",
                "Finished a task? Take\n2 minutes before starting\nthe next one. Breathe.",
                "Need to focus? Put on\nfamiliar music, no lyrics.\nLo-fi beats exist for us.",
                "Brain dump: write every\nfloating thought down.\nEmpty the RAM.",
                "Is this task actually\nimportant or just urgent-\nfeeling? Know the diff.",
                "Waiting mode activated?\nSet an alarm and do\nsomething else til then.",
                "Body doubling helps.\nHop on a focus stream\nor call a friend.",
            ],
        }

        self.category_icons = {
            'focus': '\u25c9',
            'body': '\u2661',
            'emotional': '\u2605',
            'systems': '\u2699',
        }

        self._schedule_message()
        self._animate()
        self.root.mainloop()

    def _on_click(self, event):
        self._drag_x = event.x
        self._drag_y = event.y
        if self.msg_window:
            self._hide_message()
        else:
            self.state = 'wave'
            self.state_timer = 0

    def _do_drag(self, event):
        x = self.root.winfo_x() + event.x - self._drag_x
        y = self.root.winfo_y() + event.y - self._drag_y
        self.root.geometry(f'+{x}+{y}')

    def _schedule_message(self):
        self._show_message()
        self.root.after(self.msg_interval, self._schedule_message)

    def _show_message(self):
        if self.msg_window:
            self._hide_message()

        category = random.choice(list(self.messages.keys()))
        msg = random.choice(self.messages[category])
        icon = self.category_icons.get(category, '')

        self.state = 'talking'
        self.state_timer = 0

        ax = self.root.winfo_x()
        ay = self.root.winfo_y()

        self.msg_window = tk.Toplevel(self.root)
        self.msg_window.overrideredirect(True)
        self.msg_window.attributes('-topmost', True)

        cat_colors = {
            'focus': ('#58a6ff', '#0d2137'),
            'body': ('#3fb950', '#0d2117'),
            'emotional': ('#d2a8ff', '#1d0d37'),
            'systems': ('#f0883e', '#2d1707'),
        }
        accent, bg_tint = cat_colors.get(category, ('#8b949e', '#161b22'))

        frame = tk.Frame(self.msg_window, bg='#161b22', padx=0, pady=0,
                         highlightbackground=accent, highlightthickness=2)
        frame.pack()

        # Header bar
        header = tk.Frame(frame, bg=bg_tint)
        header.pack(fill='x')
        cat_label = tk.Label(header, text=f" {icon} {category.upper()} ",
                             bg=bg_tint, fg=accent,
                             font=('Consolas', 8, 'bold'), padx=6, pady=3)
        cat_label.pack(side='left')

        # Message
        label = tk.Label(frame, text=msg, bg='#161b22', fg='#e6edf3',
                         font=('Consolas', 10), padx=12, pady=10, justify='left')
        label.pack()

        # Dismiss hint
        dismiss = tk.Label(frame, text="click to dismiss  \u00b7  right-click buddy to quit",
                           bg='#161b22', fg='#484f58', font=('Consolas', 7), pady=4)
        dismiss.pack()

        self.msg_window.update_idletasks()
        mw = self.msg_window.winfo_width()
        mh = self.msg_window.winfo_height()
        mx = ax - mw - 10
        my = ay - mh + 30
        if mx < 5:
            mx = ax + self.size + 10
        if my < 5:
            my = 5

        self.msg_window.geometry(f'+{mx}+{my}')

        for widget in [frame, header, cat_label, label, dismiss]:
            widget.bind('<Button-1>', lambda e: self._hide_message())

        self.root.after(30000, self._hide_message)

    def _hide_message(self, event=None):
        if self.msg_window:
            try:
                self.msg_window.destroy()
            except:
                pass
            self.msg_window = None
            if self.state == 'talking':
                self.state = 'idle'
                self.state_timer = 0

    def _px(self, gx, gy, color):
        x1 = gx * self.pixel
        y1 = gy * self.pixel + self.bounce_y
        self.canvas.create_rectangle(x1, y1, x1 + self.pixel, y1 + self.pixel,
                                     fill=color, outline='')

    def _draw(self):
        self.canvas.delete('all')

        # Palette
        skin = '#f0c08a'
        skin_dk = '#d4a06a'
        hair = '#3b2417'
        shirt = '#58a6ff'
        shirt_dk = '#388bfd'
        pants = '#30363d'
        shoe = '#21262d'
        eye_w = '#ffffff'
        eye_p = '#0d1117'
        mouth_c = '#d4775a'
        glasses_c = '#c9d1d9'
        laptop_b = '#484f58'
        laptop_s = '#7ee787'

        # Hair
        for gx in range(5, 11):
            self._px(gx, 2, hair)
        for gx in range(4, 12):
            self._px(gx, 3, hair)
        for gx in [4, 5, 11]:
            self._px(gx, 4, hair)

        # Head
        for gy in range(4, 9):
            for gx in range(5, 11):
                self._px(gx, gy, skin)
        self._px(4, 6, skin_dk)
        self._px(11, 6, skin_dk)

        # Glasses frame
        for gx in [5, 7, 8, 10]:
            self._px(gx, 5, glasses_c)
        self._px(5, 6, glasses_c)
        self._px(7, 6, glasses_c)
        self._px(8, 6, glasses_c)
        self._px(10, 6, glasses_c)

        # Eyes
        if self.is_blinking:
            self._px(6, 6, skin_dk)
            self._px(9, 6, skin_dk)
        elif self.state == 'wave':
            self._px(6, 5, eye_p)
            self._px(6, 6, eye_p)
            self._px(9, 5, eye_p)
            self._px(9, 6, eye_p)
        else:
            self._px(6, 5, eye_w)
            self._px(6, 6, eye_p)
            self._px(9, 5, eye_w)
            self._px(9, 6, eye_p)

        # Mouth
        if self.state == 'talking':
            if self.frame % 8 < 4:
                self._px(7, 8, mouth_c)
                self._px(8, 8, mouth_c)
            else:
                self._px(8, 8, mouth_c)
        elif self.state == 'wave':
            self._px(7, 8, mouth_c)
            self._px(8, 8, mouth_c)
        else:
            self._px(8, 8, mouth_c)

        # Neck
        self._px(7, 9, skin)
        self._px(8, 9, skin)

        # Shirt
        for gy in [9, 10, 11]:
            for gx in range(4, 12):
                self._px(gx, gy, shirt)
        self._px(7, 9, skin)
        self._px(8, 9, skin)
        for gx in range(4, 12):
            self._px(gx, 11, shirt_dk)

        # Arms
        if self.state == 'wave':
            self._px(3, 9, shirt)
            self._px(2, 8, shirt)
            self._px(2, 7, skin)
            self._px(1, 6, skin)
            if self.frame % 10 < 5:
                self._px(1, 5, skin)
            else:
                self._px(0, 5, skin)
            self._px(12, 10, shirt)
            self._px(13, 10, skin)
        elif self.state == 'typing':
            self._px(3, 10, shirt)
            self._px(2, 11, skin)
            self._px(12, 10, shirt)
            self._px(13, 11, skin)
        else:
            self._px(3, 10, shirt)
            self._px(3, 11, skin)
            self._px(12, 10, shirt)
            self._px(12, 11, skin)

        # Pants
        for gx in range(5, 11):
            self._px(gx, 12, pants)
        for gx in [5, 6]:
            self._px(gx, 13, pants)
        for gx in [9, 10]:
            self._px(gx, 13, pants)

        # Shoes
        self._px(4, 14, shoe)
        self._px(5, 14, shoe)
        self._px(6, 14, shoe)
        self._px(9, 14, shoe)
        self._px(10, 14, shoe)
        self._px(11, 14, shoe)

        # Laptop
        if self.state in ('typing', 'idle'):
            for gx in range(1, 6):
                self._px(gx, 13, laptop_b)
                self._px(gx, 12, laptop_b)
            if self.state == 'typing':
                self._px(2, 12, laptop_s)
                if self.frame % 6 < 3:
                    self._px(3, 12, laptop_s)
                if self.frame % 12 < 4:
                    self._px(4, 12, laptop_s)
            else:
                self._px(2, 12, laptop_s)
                self._px(3, 12, laptop_s)

        # Talking animation dots
        if self.state == 'talking':
            t = self.frame % 24
            dot_c = '#58a6ff'
            if t > 0:
                self._px(12, 2, dot_c)
            if t > 6:
                self._px(13, 1, dot_c)
            if t > 12:
                self._px(14, 0, dot_c)

    def _animate(self):
        self.frame += 1
        self.state_timer += 1

        self.blink_timer += 1
        if self.blink_timer > 25 and not self.is_blinking:
            if random.random() < 0.12:
                self.is_blinking = True
                self.blink_timer = 0
        if self.is_blinking:
            self.blink_timer += 1
            if self.blink_timer > 3:
                self.is_blinking = False
                self.blink_timer = 0

        if self.state == 'wave' and self.state_timer > 20:
            self.state = 'idle'
            self.state_timer = 0
        elif self.state == 'talking' and self.state_timer > 50:
            if not self.msg_window:
                self.state = 'idle'
                self.state_timer = 0
        elif self.state == 'idle' and self.state_timer > 60:
            if random.random() < 0.35:
                self.state = 'typing'
                self.state_timer = 0
        elif self.state == 'typing' and self.state_timer > 80:
            if random.random() < 0.25:
                self.state = 'idle'
                self.state_timer = 0

        if self.state in ('idle', 'typing'):
            self.bounce_y = int(math.sin(self.frame * 0.1) * 1.5)
        elif self.state == 'wave':
            self.bounce_y = int(math.sin(self.frame * 0.3) * 2.5)
        else:
            self.bounce_y = 0

        self._draw()
        self.root.after(100, self._animate)


if __name__ == '__main__':
    PixelAgent()
