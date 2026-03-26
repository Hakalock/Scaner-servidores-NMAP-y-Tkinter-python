import nmap
from tkinter import *

def scanner():
    # Obtiene la IP o dominio escrito por el usuario
    objetivo = mensaje_ip.get()
    
    # Crea el escáner de puertos
    escaner = nmap.PortScanner()

    # Ejecuta el escaneo con detección de servicios
    escaner.scan(hosts=objetivo, arguments="-sV")

    resultado = ""
    host = ""

    # Recorre los hosts encontrados
    for host in escaner.all_hosts():
        print("Dirección IP:", host)

        # Obtiene los puertos TCP del host
        tcp = escaner[host].get("tcp", {})
        
        # Recorre cada puerto y su información
        for puerto, datos in tcp.items():
            datos = [
                puerto,
                datos.get("state"),
                datos.get("name"),
                datos.get("product"),
                datos.get("version")
            ]

            # Guarda la información en una cadena
            resultado += str(datos) + "\n"
    
    # Muestra los puertos y servicios encontrados
    texto3.config(text=resultado)

    # Muestra la IP del host encontrado
    texto2.config(text=host)

# Crea la ventana principal
root = Tk()
root.title("Escáner de servidor")

# Texto de entrada
texto = Label(root, text="IP o dominio:")
texto.pack(padx=(0, 0))

# Campo donde el usuario escribe la IP o dominio
mensaje_ip = Entry(root)
mensaje_ip.pack(padx=(1, 0))

# Botón para iniciar el escaneo
boton = Button(root, text="Escanear", command=scanner)
boton.pack(padx=(2, 0))

# Muestra el host encontrado
texto2 = Label(root, text="")
texto2.pack(padx=(3, 0))

# Muestra los resultados del escaneo
texto3 = Label(root, text="")
texto3.pack(padx=(4, 0))

# Tamaño de la ventana
root.geometry("850x500")
root.resizable(True, True)

# Inicia la interfaz
root.mainloop()