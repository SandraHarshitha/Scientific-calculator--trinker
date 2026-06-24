from tkinter import *
import math

expression=""
is_degree=True
memory=0
last_answer=""
history=[]

root = Tk()
root.title("scientific calculator")
root.geometry("700x550")
root.configure(bg="#1e1e1e")

equation = StringVar()
for i in range(7):
    root.columnconfigure(i,weight=1)

for i in range(8):
    root.rowconfigure(i,weight=1)

def sample():
    pass

def press(key):
    global expression
    expression += str(key)
    equation.set(expression)
    entry.icursor(END)
def clear():
    global expression
    expression=""
    equation.set("")
def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)
def evaluate():
    global expression,last_answer
    try:
        result = str(eval(expression))
        last_answer=result
        history.append(f"{expression}={result}")
        equation.set(result)
        expression=result
        entry.icursor(END)
    except:    
        equation.set("ERROR")
        expression=""
def squareRoot():
    global expression
    try:
        result=str(math.sqrt(float(expression)))
        equation.set(result)
        expression=result
        entry.icursor(END)
    except:
        equation.set("ERROR")
        expression=""
def square():
    global expression
    try:
        result = str(float(expression)**2)
        equation.set(result)
        expression=result
        entry.icursor(END)
    except:
        equation.set("ERROR")
        expression=""
def cuberoot():
    global expression
    try:
       result=str(float(expression)**(1/3))
       equation.set(result)
       expression=result
       entry.icursor(END)
    except:
       equation.set("ERROR")
       expression=""
def factorial():
    global expression
    try:
        result=str(math.factorial(int(float(expression))))
        equation.set(result)
        expression=result
        entry.icursor(END)
    except:
        equation.set("ERROR")
        expression=""

def absolute():
    global expression
    try:
        result=str(abs(float(expression)))
        equation.set(result)
        expression=result
        entry.icursor(END)
    except: 
        equation.set("ERROR")
        expression=""

def scientificFunction(func):
    global expression
    try:
        value=float(expression)
        if func in['sin','cos','tan']and is_degree:
           value=math.radians(value)
        result=str(getattr(math,func)(value))  
        equation.set(result)
        expression=result
        entry.icursor(END) 
    except:              
        equation.set("ERROR")
        expression=""
def toggleDegreeMode():
    global is_degree
    is_degree=not is_degree
    mode_button.config(text="Deg" if is_degree else "Rad")

def memorystore():
    global memory
    try:
        memory=float(equation.get())
    except:
        memory=0

def memoryrecall():
    global expression
    expression+=str(memory)
    equation.set(expression)

def memoryclear():
    global memory 
    memory=0

def memorysubtract():
    global memory
    try:
        memory-=float(equation.get())
    except:                  
        pass

def showhistory():
    top=Toplevel(root)
    top.title("history")
    top.geometry("300x400")
    lb=Listbox(top,font=("Arial,14"))
    lb.pack(expand=True,fill=BOTH)
    for entry in history:
        lb.insert(END,entry)

def createToolTip(widget,text):
    tooltip=Toplevel(widget)
    tooltip.wm_overrideredirect(True)
    tooltip.withdraw()
    label=Label(tooltip,text=text,bg="Yellow",fg="black",padx=5,pady=2,font=("arial",9))
    label.pack()

    def enter(event):
       tooltip.deiconify()
    def move(event):
       tooltip.geometry(f"+{event.x_root+30}+{event.y_root+30}")
    def leave(event):
        tooltip.withdraw()

    widget.bind("<Enter>",enter)
    widget.bind("<Leave>",leave)
    widget.bind("<Motion>",move)

entry = Entry(root,textvariable=equation,font=("arial,26"),bg="#2e2e2e",fg="white",insertbackground="white",
relief='ridge',borderwidth=4,justify="right")
entry.grid(row=0,column=0,columnspan=7,padx=2,pady=2,sticky="nsew")
entry.focus_set()

button = [
    ('clear',1,0,clear,'clear all'),
    ('\u232b',1,1,backspace, 'Backspace'),
    ('%',1,2,lambda:press("%"), 'Modulus'),
    ('/',1,3,lambda:press("/"), 'Divide'),
    ('sqrt',1,4,squareRoot, 'Square root'),
    ('x²',1,5,square, 'Square'),
    ('∛x',1,6,cuberoot, 'Cube root'),

    ('7',2,0,lambda:press("7"), 'Number 7'),
    ('8',2,1,lambda:press("8"), 'Number 8'),
    ('9',2,2,lambda:press("9"), 'Number 9'),
    ('*',2,3,lambda:press("*"), 'Multiply'),
    ('(',2,4,lambda:press("("), 'open bracket'),
    (')',2,5,lambda:press(")"), 'Close bracket'),
    ('pi',2,6,lambda:press(str(math.pi)), 'pi'),

    ('4',3,0,lambda:press("4"), 'Number 4'), 
    ('5',3,1,lambda:press("5"), 'Number 5'),
    ('6',3,2,lambda:press("6"), 'Number 6'),
    ('-',3,3,lambda:press("-"), 'Subtract'),
    ('sin',3,4,lambda:scientificFunction("sin"), 'Sine'),
    ('cos',3,5,lambda:scientificFunction("cos"), 'Cosine'),
    ('e',3,6,lambda:press(str(math.e)), 'Eulers number'),

    ('1',4,0,lambda:press("1"), 'Number 1'),
    ('2',4,1,lambda:press("2"), 'Number 2'),
    ('3',4,2,lambda:press("3"), 'Number 3'),
    ('+',4,3,lambda:press("+"), 'Add'),
    ('tan',4,4,lambda:scientificFunction("tan"), 'Tangent'),
    ('log',4,5,lambda:scientificFunction("log10"), 'Log base 10'),
    ('t',4,6,lambda:press(str(2*math.pi)), 'Tau'),

    ('0',5,0,lambda:press("0"), 'Number 0'),
    ('.',5,1,lambda:press("."), 'Decimal'),
    ('=',5,2,evaluate, 'Evaluate'),
    ('exp',5,3,lambda:scientificFunction("exp"), 'Exponential'),
    ('ln',5,4,lambda:scientificFunction("log"), 'Natural log'),
    ('!',5,5,factorial, 'Factorial'),              
    ('Ans',5,6,lambda:press(last_answer), 'Last answer'),

    ('|x|',6,0,absolute, 'Absolute value'),
    ('x^y',6,1,lambda:press("**"), 'Power'),
    ('M+',6,2,memorystore, 'Memory store'),
    ('M-',6,3,memorysubtract, 'Memory subtract'),
    ('Mc',6,4,memoryclear, 'Memory clear'),
    ('MR',6,5,memoryrecall, 'Memory recall'),
    ('Hist',6,6,showhistory, 'Show history'),
]

for (textName, rowNumber, columnNumber, fun, tooltip) in button:

    btn = Button(root,text=textName,command=fun,padx=10,pady=10,bg="#2e2e2e",fg="white",font=("arial,16"),activebackground="#555",activeforeground="white",bd=2)
    btn.grid(row=rowNumber,column=columnNumber,padx=1,pady=1,sticky="nsew")
    createToolTip(btn,tooltip)

mode_button=Button(root,text="Deg",command=toggleDegreeMode,font=('Arial',16),bg="#444",fg="white")
mode_button.grid(row=7,column=0,columnspan=7,sticky="nsew",padx=1,pady=1)
createToolTip(mode_button,"Degree/Radiance")

def keyInput(event):
    global expression
    if event.char in "0123456789+-*/%.()":
        press(event.char)
    elif event.keysym == "Return":
        evaluate()
    elif event.keysym =="Backspace":
        backspace()
    elif event.char in "cC":
        clear()

root.bind("<Key>",keyInput)        
        


root.mainloop()
