# Developer: Universidad
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import time

# crear Ventana
v0=Tk()
v0.title("CONTROL GPIO UNAH")
v0.geometry("600x400+0+0")
# declarar variables tipo image
img_on=Image.open("/home/klopz7/proyecto_gpio/assets/on.png")
img_on = img_on.resize((50, 50), Image.LANCZOS)
img_on = ImageTk.PhotoImage(img_on)
img_off = Image.open("/home/klopz7/proyecto_gpio/assets/off.png")
img_off = img_off.resize((50, 50), Image.LANCZOS)
img_off = ImageTk.PhotoImage(img_off)

def limpiarcampos():
                    horai.set('')
                    minini.set('')
                    horaf.set('')
                    minf.set('')

def save():
           print ("Saving...")
           mi=str(minini.get())
           hi=str(horai.get())
           hf=str(horaf.get())
           mf=str(minf.get())
           dia="*"
           mes="*"
           ism="*"
           tab=" "
           user="root"
           path1="/home/klopz7/proyecto_gpio/scripts/on17.sh"
           path2="/home/klopz7/proyecto_gpio/scripts/off17.sh"

           cadena1=(str(mi)+''+str(tab)+''+str(hi)+''+str(tab)+''+str(dia)+''+str(tab)+''+str(mes)+''+str(tab)+''+str(ism)+''+str(tab)+''+str(user)+''+str(tab)+''+str(path1))
           cadena2=(str(mf)+''+str(tab)+''+str(hf)+''+str(tab)+''+str(dia)+''+str(tab)+''+str(mes)+''+str(tab)+''+str(ism)+''+str(tab)+''+str(user)+''+str(tab)+''+str(path2))

           os.system("sudo chmod -R 777 /etc/cron.d/evento1")
           os.system("sudo chmod -R 777 /etc/cron.d/evento2")

           pf1=open("/etc/cron.d/evento1","w")
           pf1.write(cadena1)
           pf1.write("\n")
           pf1.close()

           pf2=open("/etc/cron.d/evento2","w")
           pf2.write(cadena2)
           pf2.write("\n")
           pf2.close()

           time.sleep(0.1)
           
           os.system("sudo chmod -R 755 /etc/cron.d/evento1")
           os.system("sudo chmod -R 755 /etc/cron.d/evento2")
           time.sleep(0.1)
           os.system("sudo /etc/init.d/cron restart")
           limpiarcampos()
           v1.destroy()
           
           
def save2():
           print ("Saving...")
           mi=str(minini.get())
           hi=str(horai.get())
           dia="*"
           mes="*"
           ism="*"
           tab=" "
           user="root"
           path1="/home/cubillax/respaldoDB.sh"
           cadena1=(str(mi)+''+str(tab)+''+str(hi)+''+str(tab)+''+str(dia)+''+str(tab)+''+str(mes)+''+str(tab)+''+str(ism)+''+str(tab)+''+str(user)+''+str(tab)+''+str(path1))
           os.system("sudo chmod -R 777 /etc/cron.d/respaldo")
          
           pf1=open("/etc/cron.d/respaldo","w")
           pf1.write(cadena1)
           pf1.write("\n")
           pf1.close()

           time.sleep(0.1)
           os.system("sudo chmod -R 755 /etc/cron.d/respaldo")
           time.sleep(0.1)
           os.system("sudo /etc/init.d/cron restart")
           limpiarcampos()
           messagebox.showinfo("INFO",message="Respaldo Programado Con Exito")
def save3():
           print ("Saving...")
           mi=str(minini.get())
           hi=str(horai.get())
           dia="*"
           mes="*"
           ism="*"
           tab=" "
           user="root"
           path1="/home/cubillax/EnvioDB.sh"
           cadena1=(str(mi)+''+str(tab)+''+str(hi)+''+str(tab)+''+str(dia)+''+str(tab)+''+str(mes)+''+str(tab)+''+str(ism)+''+str(tab)+''+str(user)+''+str(tab)+''+str(path1))
           os.system("sudo chmod -R 777 /etc/cron.d/EnvioEmail")
          
           pf1=open("/etc/cron.d/EnvioEmail","w")
           pf1.write(cadena1)
           pf1.write("\n")
           pf1.close()

           time.sleep(0.1)
           os.system("sudo chmod -R 755 /etc/cron.d/EnvioEmail")
           time.sleep(0.1)
           os.system("sudo /etc/init.d/cron restart")
           limpiarcampos()
           messagebox.showinfo("INFO",message="Envio de Correo Programado Con Exito")

def temporizador():
                    global v1
                    v1=Toplevel()
                    v1.title("Temporizador")
                    v1.geometry("300x300+300+200")
                    text2=font.Font(family="Helvetica",size=12)
                    label_horai=Label(v1,text="Hora Inicial:",font=text2).place(x=10,y=50)
                    label_minini=Label(v1,text="Minuto Inicial:",font=text2).place(x=10,y=90)
                    label_horaf=Label(v1,text="Hora Final:",font=text2).place(x=10,y=130)
                    label_minf=Label(v1,text="Minuto Final :",font=text2).place(x=10,y=170)

                    global horai,minini,horaf,minf
                    horai=StringVar()
                    minini=StringVar()
                    horaf=StringVar()
                    minf=StringVar()

                    txt_horai=Entry(v1,textvariable=horai,width=10).place(x=120,y=50)
                    txt_minini=Entry(v1,textvariable=minini,width=10).place(x=120,y=90)
                    txt_horaf=Entry(v1,textvariable=horaf,width=10).place(x=120,y=130)
                    txt_minf=Entry(v1,textvariable=minf,width=10).place(x=120,y=170)



                    btn_save=Button(v1,text="Save",bg="red",command=save).place(x=150,y=220)
                    
                    

def temporizador2():
                    v2=Toplevel()
                    v2.title("Temporizador")
                    v2.geometry("300x300+300+200")
                    text2=font.Font(family="Helvetica",size=12)
                    label_horai=Label(v2,text="Hora Inicial:",font=text2).place(x=10,y=50)
                    label_minini=Label(v2,text="Minuto Inicial:",font=text2).place(x=10,y=90)
                    
                    global horai,minini
                    horai=StringVar()
                    minini=StringVar()
                    
                    txt_horai=Entry(v2,textvariable=horai,width=10).place(x=120,y=50)
                    txt_minini=Entry(v2,textvariable=minini,width=10).place(x=120,y=90)

                    btn_save=Button(v2,text="Save_BKDB",bg="red",command=save2).place(x=150,y=220)                                   
                    v1.mainloop()

def temporizador3():
                    v3=Toplevel()
                    v3.title("Temporizador Email")
                    v3.geometry("300x300+300+200")
                    text2=font.Font(family="Helvetica",size=12)
                    label_horai=Label(v3,text="Hora Inicial:",font=text2).place(x=10,y=50)
                    label_minini=Label(v3,text="Minuto Inicial:",font=text2).place(x=10,y=90)
                    
                    global horai,minini
                    horai=StringVar()
                    minini=StringVar()
                    
                    txt_horai=Entry(v3,textvariable=horai,width=10).place(x=120,y=50)
                    txt_minini=Entry(v3,textvariable=minini,width=10).place(x=120,y=90)

                    btn_save=Button(v3,text="Save_EnvioEmail",bg="red",command=save3).place(x=150,y=220)                                   
                    v1.mainloop()                    

def encender():
               print("encendido")
               os.system("sudo /./home/klopz7/proyecto_gpio/scripts/on17.sh &")
    
def apagar():
             print("apagado")
             os.system("sudo /./home/klopz7/proyecto_gpio/scripts/off17.sh &")

def encenderC():
                print("Encender via C")
                os.system("sudo /./home/klopz7/proyecto_gpio/c_src/gpio17_on.c &")
             
def apagarC():
              print("Apagar via C")
              os.system("sudo /./home/klopz7/proyecto_gpio/c_src/gpio17_off.c &")

def actualiza():
                #os.system('sshpass -p "1234567" ssh -l pi 172.20.10.3 "sudo gpio read 0" > /home/cubillax/vlam5/estado.txt')
                #os.system('sshpass -p "1234567" ssh -l pi 172.20.10.3 "sudo gpio read 0" | tee /home/cubillax/vlam5/estado.txt > /dev/null')

                pf=open("/home/klopz7/proyecto_gpio/data/estado.txt","r")
                for linea in pf:
                                campo=linea.split("\n")
                                campof=campo[0]
                                if (campof=="1"):
                                                 btn_encender=Button(v0,image=img_on).place(x=390,y=150)
                                                 v0.after(1000,actualiza)
                                if (campof=="0"):
                                                 btn_apagar=Button(v0,image=img_off).place(x=390,y=150)
                                                 v0.after(1000,actualiza)


actualiza()




text1=font.Font(family="Arial",size=20)
label_t=Label(v0,text="MICROPROCESADOR ",font=text1).place(x=100,y=5)
label_bash=Label(v0,text="BASH",font=text1).place(x=90,y=120)
label_c=Label(v0,text="C",font=text1).place(x=90,y=270)

btn_on=Button(v0,text="ON",command=encender).place(x=220,y=100)
btn_off=Button(v0,text="OFF",command=apagar).place(x=220,y=150)
btn_tiempo=Button(v0,text="Timer",command=temporizador).place(x=400,y=80)
btn_tiempo=Button(v0,text="Timer-RespaldoDB",command=temporizador2).place(x=400,y=280)
btn_tiempo=Button(v0,text="Timer-EnvioEmail",command=temporizador3).place(x=400,y=320)
btn_onc=Button(v0,text="ON",command=encenderC).place(x=220,y=250)
btn_offc=Button(v0,text="OFF",command=apagarC).place(x=220,y=300)



v0.mainloop()
