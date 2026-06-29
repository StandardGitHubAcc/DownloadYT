import tkinter as tk

# probably not exactly applicable since this is outside the class, but still interesting
#https://www.geeksforgeeks.org/python/name-mangling-in-python/
# could probably move this inside the class
# there probably isn't any real performance gain from having this outside the class, shared by all instances
def _callback(event):
        #event.widget._for.toggle() # works for tk.Checkbutton, doesn't work for ttk.Checkbutton
        event.widget._for.invoke() # works for both tk.Checkbutton and ttk.Checkbutton,
        #   probably also more reliable since it simulates a user click, which is what I want anyways

class checkLabel:
    def __init__(self, master, text, _for, **kw):
        #self.label = tk.Label(master, text=text, cursor="hand2", **kw)
        self.label = tk.Label(master, text=text, **kw)
        self.label._for = _for
        self.label.bind("<Button-1>", _callback)
    
    def grid(self, cnf={}, **kw):
        self.label.grid(cnf, **kw)

    def pack(self, cnf={}, **kw):
        self.label.pack(cnf, **kw)

    def place(self, cnf={}, **kw):
        self.label.place(cnf, **kw)