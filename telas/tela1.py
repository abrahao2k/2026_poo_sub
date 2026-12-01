from tkinter import * # importa a biblioteca
janela = Tk() # cria a janela

rotulo = Label(janela,text="Olá, Mundo!")
rotulo.grid(row=0,column=0)

rotulo2 = Label(janela,text="Tudo bem?")
rotulo2.grid(row=1,column=1)

sair = Button(janela)
sair.grid(row=2,column=1)
sair["text"] = "SAIR"
sair["width"] = 10
sair["command"] = quit

janela.mainloop() # mostra a janela
