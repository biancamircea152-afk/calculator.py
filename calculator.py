import tkinter as tk
import math

def apasa(tasta):
    curent = ecran.get()
    if curent in ["Eroare!", "Eroare: div/0"]:
        ecran.delete(0, tk.END)
        curent = ""
    ecran.delete(0, tk.END)
    ecran.insert(tk.END, curent + str(tasta))
  
def sterge():
    ecran.delete(0, tk.END)

def calculeaza():
    try:
        expresie = ecran.get()
        if not expresie:
            return
            
        expresie = expresie.replace('^', '**')
        
        rezultat = eval(expresie)
        
        if len(str(rezultat)) > 12:
            rezultat_str = "{:.8g}".format(float(rezultat))
        else:
            rezultat_str = str(rezultat)
            
        ecran.delete(0, tk.END)
        ecran.insert(tk.END, rezultat_str)
    except ZeroDivisionError:
        ecran.delete(0, tk.END)
        ecran.insert(tk.END, "Eroare: div/0")
    except Exception:
        ecran.delete(0, tk.END)
        ecran.insert(tk.END, "Eroare!")

def radical():
    try:
        valoare = float(ecran.get())
        if valoare < 0:
            ecran.delete(0, tk.END)
            ecran.insert(tk.END, "Eroare!")
        else:
            rezultat = math.sqrt(valoare)
            rezultat_str = "{:.8g}".format(rezultat) if len(str(rezultat)) > 12 else str(rezultat)
            ecran.delete(0, tk.END)
            ecran.insert(tk.END, rezultat_str)
    except Exception:
        ecran.delete(0, tk.END)
        ecran.insert(tk.END, "Eroare!")

def apasare_tasta(event):
    tasta = event.char
    tasta_speciala = event.keysym
    
    if tasta in '0123456789+-*/.%^':
        apasa(tasta)
        return 'break'
    
    elif tasta_speciala in ['Return', 'KP_Enter']:
        calculeaza()
        return 'break'
        
    elif tasta_speciala == 'BackSpace':
        curent = ecran.get()
        if curent in ["Eroare!", "Eroare: div/0"]:
            ecran.delete(0, tk.END)
        else:
            ecran.delete(0, tk.END)
            ecran.insert(tk.END, curent[:-1])
        return 'break'
        
    elif tasta_speciala == 'Escape' or tasta.lower() == 'c':
        sterge()
        return 'break'

fereastra = tk.Tk()
fereastra.title("Calculator Dark Mode High Contrast")
fereastra.geometry("340x480")
fereastra.configure(bg="#000000") 

fereastra.bind('<Key>', apasare_tasta)

ecran = tk.Entry(fereastra, font=("Arial", 36), borderwidth=0, relief="flat", justify="right",
                 bg="#000000", fg="#FFFFFF", insertbackground="white")
ecran.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=25, pady=20, padx=15)

ecran.bind("<FocusIn>", lambda e: fereastra.focus_set())

butoane = [
    ('C', 1, 0), ('√', 1, 1), ('^', 1, 2), ('/', 1, 3),
    ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
    ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
    ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
    ('%', 5, 0), ('0', 5, 1), ('.', 5, 2), ('=', 5, 3)
]

color_fundal_buton_numere = "#1C1C1E"
color_fundal_buton_operator = "#FF9F0A"
color_fundal_buton_clear = "#D32F2F"
color_text_buton_operator = "#000000"

for (text, rand, coloana) in butoane:
    if text == '=':
        btn = tk.Button(fereastra, text=text, font=("Arial", 18, "bold"), 
                        bg=color_fundal_buton_operator, fg=color_text_buton_operator, 
                        borderwidth=0, activebackground="#FFA726", 
                        command=calculeaza)
    elif text == 'C':
        btn = tk.Button(fereastra, text=text, font=("Arial", 18, "bold"), 
                        bg=color_fundal_buton_clear, fg="#FFFFFF", borderwidth=0, 
                        activebackground="#EF5350", command=sterge)
    elif text == '√':
        btn = tk.Button(fereastra, text=text, font=("Arial", 18, "bold"), 
                        bg=color_fundal_buton_numere, fg="#FFFFFF", borderwidth=0, 
                        activebackground="#424242", command=radical)
    elif text in ['^', '%', '/', '*', '-', '+']:
        btn = tk.Button(fereastra, text=text, font=("Arial", 18, "bold"), 
                        bg=color_fundal_buton_operator, fg=color_text_buton_operator, 
                        borderwidth=0, activebackground="#FFA726", 
                        command=lambda t=text: apasa(t))
    else: 
        btn = tk.Button(fereastra, text=text, font=("Arial", 18), 
                        bg=color_fundal_buton_numere, fg="#FFFFFF", 
                        borderwidth=0, activebackground="#424242", 
                        command=lambda t=text: apasa(t))
    
    btn.grid(row=rand, column=coloana, sticky="nsew", padx=4, pady=4)

for i in range(6):
    fereastra.grid_rowconfigure(i, weight=1)
for i in range(4):
    fereastra.grid_columnconfigure(i, weight=1)

if __name__ == "__main__":
    fereastra.mainloop()
