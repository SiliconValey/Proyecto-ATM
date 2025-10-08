import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from cajero_atm_ui import Ui_MainWindow
from PySide6.QtCore import Qt



class MiVentana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ----- Configuración del textbox -----
        # Hacemos que el texto se vea como contraseña
        self.ui.txtClave.setEchoMode(self.ui.txtClave.EchoMode.Password)
        self.ui.txtClave.setReadOnly(True)  # Solo se escribe con los botones
        
        #Oculto las opciones del menu.
        self.ui.lblMenu.setVisible(False)
        self.ui.lblMostrarSaldo.setVisible(False)
        self.ui.lblExtraerDinero.setVisible(False)
        self.ui.lblImprimirMov.setVisible(False)
        self.ui.lblTransacciones.setVisible(False)
        
        #Guardo los parametros originales de Menu
        self.menu_texto_original = self.ui.lblMenu.text()
        self.menu_alineacion_original = self.ui.lblMenu.alignment()
        self.menu_estilo_original = self.ui.lblMenu.styleSheet()

        # Variable para guardar el PIN ingresado
        self.pin_ingresado = ""
        self.pin_correcto = "1234"  # PIN correcto para validación
        self.intentos_restantes = 3  # Número de intentos permitidos
        self.cuenta_bloqueada = False  # Estado de la cuenta
        
        # conectar botones numericos con lambda
        # for i in range(10):
        #     getattr(self.ui, f"button_{i}").clicked.connect(lambda _, x=i: self.tecla_presionada(str(x)))
        
        

        # ----- Conectar botones numéricos -----
        self.ui.button_0.clicked.connect(lambda: self.tecla_presionada("0"))
        self.ui.button_1.clicked.connect(lambda: self.tecla_presionada("1"))
        self.ui.button_2.clicked.connect(lambda: self.tecla_presionada("2"))
        self.ui.button_3.clicked.connect(lambda: self.tecla_presionada("3"))
        self.ui.button_4.clicked.connect(lambda: self.tecla_presionada("4"))
        self.ui.button_5.clicked.connect(lambda: self.tecla_presionada("5"))
        self.ui.button_6.clicked.connect(lambda: self.tecla_presionada("6"))
        self.ui.button_7.clicked.connect(lambda: self.tecla_presionada("7"))
        self.ui.button_8.clicked.connect(lambda: self.tecla_presionada("8"))
        self.ui.button_9.clicked.connect(lambda: self.tecla_presionada("9"))

        # ----- Conectar botones de control -----
        self.ui.button_enter.clicked.connect(self.accion_enter)
        self.ui.button_back.clicked.connect(self.accion_back)
        self.ui.button_menu.clicked.connect(self.accion_menu)
        self.ui.button_exit.clicked.connect(self.accion_exit)
        
        #Deshabilitar botones menu y back al inicio
        self.ui.button_menu.setEnabled(False)
        self.ui.button_back.setEnabled(False)

    # ====== MÉTODOS ======
    def tecla_presionada(self, valor: str):
        """Agrega el dígito presionado al PIN si la cuenta no esta  bloqueada"""
        if self.cuenta_bloqueada:
            return  # No hacer nada si la cuenta está bloqueada
        
        self.pin_ingresado += valor
        self.ui.txtClave.setText(self.pin_ingresado)
        #print(f"Tecla presionada: {valor}, PIN actual: {self.pin_ingresado}")

    def accion_back(self):
        """Borra el último dígito"""
        if self.cuenta_bloqueada:
            return  # No hacer nada si la cuenta está bloqueada
        
        self.pin_ingresado = self.pin_ingresado[:-1]
        self.ui.txtClave.setText(self.pin_ingresado)
        #print(f"Back presionado, PIN actual: {self.pin_ingresado}")

    def accion_menu(self):
        """Muestra el menú si el PIN es correcto"""
        if not self.cuenta_bloqueada:
            #Si el menu ya esta en una opcion seleccionada, restablecerlo
            if self.ui.lblMenu.text() != self.menu_texto_original:
                self.ui.lblMenu.setText(self.menu_texto_original)
                self.ui.lblMenu.setAlignment(self.menu_alineacion_original)
                self.ui.lblMenu.setStyleSheet(self.menu_estilo_original)
              
            self.ui.lblMenu.setVisible(True)
            self.ui.lblMostrarSaldo.setVisible(True)
            self.ui.lblExtraerDinero.setVisible(True)
            self.ui.lblImprimirMov.setVisible(True)
            self.ui.lblTransacciones.setVisible(True)
            self.ui.button_back.setEnabled(False)  # Deshabilitar botón "back" en el menú
            
            #Oculto los elementos de ingreso de PIN
            self.ui.label_clave.setVisible(False)
            self.ui.txtClave.setVisible(False)
            self.ui.lblMessagePin.setVisible(False)
            self.ui.lblBienvenido.setVisible(False)
            
            #Valido la opcion del user
            self.ui.button_1.clicked.connect(lambda: self.seleccionar_opcion("1"))
            self.ui.button_2.clicked.connect(lambda: self.seleccionar_opcion("2"))
            self.ui.button_3.clicked.connect(lambda: self.seleccionar_opcion("3"))
            self.ui.button_4.clicked.connect(lambda: self.seleccionar_opcion("4"))
            
    def seleccionar_opcion(self, opcion: str):
        if opcion == "1":
        #Oculto las opciones del menu que no fueron seleccionadas
            self.ui.lblMostrarSaldo.setVisible(False)
            self.ui.lblExtraerDinero.setVisible(False)
            self.ui.lblImprimirMov.setVisible(False)
            self.ui.lblTransacciones.setVisible(False)
            #Muestro la opcion seleccionada
            texto_menu = self.ui.lblMenu.text()
            self.ui.lblMenu.setText("Extraer Dinero")
            self.ui.lblMenu.setAlignment(Qt.AlignCenter)         
            
            

    def accion_enter(self):
        """Procesa el PIN ingresado"""
        if self.cuenta_bloqueada:
            self.ui.lblMessagePin.setText("Cuenta bloqueada.")
            self.ui.lblMessagePin.setStyleSheet("color: red; font:bold 12pt;")
            self.ui.lblMessagePin.setAlignment(Qt.AlignCenter)

            return
        
        #print(f"Enter presionado, PIN ingresado: {self.pin_ingresado}")

        # Ejemplo simple de validación
        if self.pin_ingresado == self.pin_correcto:
            #PIN correcto
            self.ui.lblMessagePin.setText("PIN Correcto.")
            self.ui.lblMessagePin.setStyleSheet("color: green; font:bold 12pt;")
            self.ui.lblMessagePin.setAlignment(Qt.AlignCenter)
            
            print("PIN correcto")
            # Aquí podrías mostrar otra pantalla o habilitar el menú
            self.intentos_restantes = 3  # Resetear intentos
            # Habilitar botones "menu" y "back"
            self.ui.button_menu.setEnabled(True)
            self.ui.button_back.setEnabled(True)
             
        else:
            print("PIN incorrecto")
            self.intentos_restantes -= 1
            if self.intentos_restantes > 0:
                self.ui.lblMessagePin.setText(f"PIN Incorrecto. Intentos restantes: {self.intentos_restantes}")
                self.ui.lblMessagePin.setStyleSheet("color: orange; font:bold 12pt;")
                self.ui.lblMessagePin.setAlignment(Qt.AlignCenter)
            else:
                self.ui.lblMessagePin.setText("Cuenta bloqueada.")
                self.ui.lblMessagePin.setStyleSheet("color: red; font:bold 12pt;")
                self.ui.lblMessagePin.setAlignment(Qt.AlignCenter)
                self.cuenta_bloqueada = True  # Bloquear la cuenta

        # Limpiar después de validar
        self.pin_ingresado = ""
        self.ui.txtClave.clear()
        

    

    def accion_exit(self):
        #print("Exit presionado")
        self.close()  # Cierra la aplicación


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiVentana()
    ventana.show()
    sys.exit(app.exec())
