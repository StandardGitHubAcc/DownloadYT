
#from tkinter import ttk
import tkinter as tk

# probably not exactly applicable since this is outside the class, but still interesting
#https://www.geeksforgeeks.org/python/name-mangling-in-python/
# could probably move this inside the class
# there probably isn't any real performance gain from having this outside the class, shared by all instances
def _callback(event):
        #event.widget._for.toggle() # works for tk.Checkbutton, doesn't work for ttk.Checkbutton
        event.widget._for.invoke() # works for both tk.Checkbutton and ttk.Checkbutton,
        #   probably also more reliable since it simulates a user click, which is what I want anyways

# def _ttk_callback(event):
#         print(event.widget.value)
#         print(event.widget.variable)

class checkLabel:
    def __init__(self, master, text, _for, **kw):
        # print(type(_for), type(tk.Checkbutton))
        # print(type(_for) == tk.Checkbutton)

        #self.label = tk.Label(master, text=text, cursor="hand2", **kw)
        self.label = tk.Label(master, text=text, **kw)
        self.label._for = _for
        self.label.bind("<Button-1>", _callback)

        # if type(_for) == tk.Checkbutton:
        #     self.label = tk.Label(master, text=text, cursor="hand2", **kw)
        #     self.label._for = _for
        #     self.label.bind("<Button-1>", _tk_callback)
        # else: # type(_for) == ttk.Checkbutton:
        #     self.label = ttk.Label(master, text=text, cursor="hand2", **kw)
        #     self.label._for = _for
        #     self.label.bind("<Button-1>", _ttk_callback)
        
    # popup_repeatChoiceLabel = tk.Label(subFrame, text="Don't ask again", cursor="hand2")
    # popup_repeatChoiceLabel._for = popup_repeatChoiceCheck
    # popup_repeatChoiceLabel.bind("<Button-1>", callback)
    
    def grid(self, cnf={}, **kw):
        self.label.grid(cnf, **kw)

    def pack(self, cnf={}, **kw):
        self.label.pack(cnf, **kw)

    def place(self, cnf={}, **kw):
        self.label.place(cnf, **kw)



