import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import Qt

# Importamos las interfaces desde la carpeta Forms
from Forms.login_ui import Ui_MainWindow as Ui_Login
from Forms.menu_ui import Ui_MainWindow as Ui_Menu
from Forms.saldo_ui import Ui_MainWindow as Ui_Saldo


# -----------------------------
# Ventana de Login
# -----------------------------
class VentanaLogin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Login()
        self.ui.setupUi(self)

        # Configuración de la pantalla de login
        self.ui.lblMessagePin.setAlignment(Qt.AlignCenter)
        self.ui.txtClave.setEchoMode(self.ui.txtClave.EchoMode.Password)
        self.ui.txtClave.setReadOnly(True)

        self.pin_ingresado = ""
        self.pin_correcto = "1234"
        self.intentos_restantes = 3
        self.cuenta_bloqueada = False

        # Conectar los botones numéricos
        for i in range(10):
            getattr(self.ui, f"button_{i}").clicked.connect(
                lambda _, x=i: self.tecla_presionada(str(x))
            )

        # Conectar los botones de control
        self.ui.button_enter.clicked.connect(self.accion_enter)
        self.ui.button_back.clicked.connect(self.accion_back)
        self.ui.button_menu.clicked.connect(self.abrir_menu)
        self.ui.button_exit.clicked.connect(self.close)

        # Deshabilitar el botón de menú al inicio
        self.ui.button_menu.setEnabled(False)

    def tecla_presionada(self, valor):
        if self.cuenta_bloqueada:
            return
        self.pin_ingresado += valor
        self.ui.txtClave.setText(self.pin_ingresado)

    def accion_back(self):
        if self.cuenta_bloqueada:
            return
        self.pin_ingresado = self.pin_ingresado[:-1]
        self.ui.txtClave.setText(self.pin_ingresado)

    def accion_enter(self):
        if self.cuenta_bloqueada:
            self.ui.lblMessagePin.setText("Cuenta bloqueada.")
            self.ui.lblMessagePin.setStyleSheet("color: red; font-weight: bold;")
            return

        if self.pin_ingresado == self.pin_correcto:
            self.ui.lblMessagePin.setText("PIN Correcto.")
            self.ui.lblMessagePin.setStyleSheet("color: green; font-weight: bold;")
            self.ui.button_menu.setEnabled(True)
            self.intentos_restantes = 3
        else:
            self.intentos_restantes -= 1
            if self.intentos_restantes > 0:
                self.ui.lblMessagePin.setText(
                    f"PIN Incorrecto - quedan {self.intentos_restantes} intentos."
                )
                self.ui.lblMessagePin.setStyleSheet("color: orange; font-weight: bold;")
            else:
                self.ui.lblMessagePin.setText("Cuenta bloqueada.")
                self.ui.lblMessagePin.setStyleSheet("color: red; font-weight: bold;")
                self.cuenta_bloqueada = True

        self.pin_ingresado = ""
        self.ui.txtClave.clear()

    def abrir_menu(self):
        # Abrir la ventana del menú
        self.menu_window = VentanaMenu()
        self.menu_window.show()
        self.close()  # Cierra la pantalla de login


# -----------------------------
# Ventana del Menú
# -----------------------------
class VentanaMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Menu()
        self.ui.setupUi(self)

        # Conectar los botones del menú
        self.ui.button_1.clicked.connect(self.abrir_saldo)   # Opción Consultar Saldo
        self.ui.button_exit.clicked.connect(self.close)

    def abrir_saldo(self):
        # Abrir la ventana de saldo
        self.saldo_window = VentanaSaldo()
        self.saldo_window.show()
        self.close()  # Cierra el menú actual


# -----------------------------
# Ventana de Saldo
# -----------------------------
class VentanaSaldo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Saldo()
        self.ui.setupUi(self)

        # Configurar la pantalla de saldo
        #self.ui.lblSaldo.setAlignment(Qt.AlignCenter)
        self.saldo = 15000.00  # Saldo de ejemplo
        self.ui.lineEdit.setText(f"${self.saldo:,.2f}")

        self.ui.button_exit.clicked.connect(self.close)
        
        if self.ui.button_menu:
            self.ui.button_menu.clicked.connect(self.abrir_menu)
        
    def abrir_menu(self):
        # Abrir la ventana del menú
        self.menu_window = VentanaMenu()
        self.menu_window.show()
        self.close()  # Cierra la pantalla de saldo


# -----------------------------
# Punto de entrada
# -----------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaLogin()
    ventana.show()
    sys.exit(app.exec())
