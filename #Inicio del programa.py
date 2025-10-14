#Inicio del programa

# Variables iniciales
saldo = 5000              # Saldo inicial de la cuenta
pin_correcto = "1234"     # PIN solicitado
intentos_pin = 0          # Contador de intentos de PIN
max_intentos = 3          # Maximo de intentos permitidos
retiro_maximo = 1000      # Limite maximo de retiro por transaccion
deposito_maximo = 5000    # Limite maximo de depósito por transaccion
historial = []            # Lista para almacenar historial de transacciones
ahorro = 0
#Historial
def mostrar_historial(historial):
    if historial:                                            # Si hay transacciones registradas
        print("----- Historial de Transacciones -----")
        for i in range(len(historial)):                      # Recorre todas las transacciones
            print(f"{i+1}. {historial[i]}")                  # Imprime cada transacción numerada
    else:
        print("No hay transacciones registradas aun.")       # Envia un mensaje si el historial esta vacio

#Validacion del PIN
def validar_pin(pin_correcto, max_intentos):
    for i in range(max_intentos):                                       # Permite un maximo de intentos
        pin_ingresado = input("Ingrese su PIN de 4 digitos: ")          # Solicita al usuario el PIN
        if pin_ingresado == pin_correcto:                               # Verifica si el PIN esta correcto
            print("PIN correcto. ¡Bienvenido al cajero automático!")    # Da el mensaje de bienvenida
            return True                                                 # Retorna True si el PIN es correcto
        else:
            intentos_restantes = max_intentos - (i + 1)                            # Calcula los intentos restantes
            print(f"PIN incorrecto. Intentos restantes: {intentos_restantes}")     # Muestra un mensaje de error
    print("Maximo de intentos alcanzado. Intentalo mas tarde.")                    # Marca el limite de intentos
    return False                                                                   # Se retorna Falso si se exceden los intentos

#Cambio del PIN
def cambiar_pin(pin_correcto):
    pin_actual = input("Ingrese su PIN actual: ")                      # Solicita PIN actual
    if pin_actual != pin_correcto:                                     # Validar PIN actual
        print("PIN incorrecto. No se puede cambiar.")
        return False
    nuevo_pin = input("Ingrese nuevo PIN de 4 digitos: ")              # Solicita nuevo PIN
    if len(nuevo_pin) != 4:                                            # Validar el pin y que no sea igual al anterior
        print("PIN invalido. Debe tener 4 digitos.")
        return False
    if nuevo_pin == pin_correcto:
        print("El nuevo PIN no debe ser igual al anterior.")
        return False
    print("PIN cambiado correctamente.")                             #Retorna a un verdadero cuando el pin es de 4 digitos
    return True


#Consulta de saldo
def consultar_saldo(saldo):
    print(f"Su saldo actual es: ${saldo}")                         # Muestra el saldo actual de la cuenta

#Deposito del dinero
def depositar(saldo, historial, deposito_maximo):
    while True:
        monto = float(input("\nIngresar un monto a depositar: "))          # Solicita monto a depositar
        if monto <= 0:                                                   # Verifica que sea positivo
            print("El monto debe ser positivo.")                         # Muestra un mensaje de error
            continue                                     
        if monto > deposito_maximo:                                      # Verifica que no exceda el límite
            print(f"El deposito maximo permitido es ${deposito_maximo}") # Muestra un mensaje de advertencia
            continue                                     
        else:
            saldo += monto                                                   # Suma el deposito con el saldo
            historial.append(f"Deposito: +${monto} Saldo: ${saldo}")         # Registra la transacción del historial
            print(f"Deposito exitoso. Su nuuevo saldo es: ${saldo}")         # Muestra un mensaje de confirmación
            return saldo, historial                                          # Retorna saldo e historial actualizados

#Retirar el dinero                                          # Retorna saldo y historial actualizados
def retirar(saldo, historial):
    monto = float(input("Ingrese monto a retirar: "))
    comision = 1
    if monto > 0 and (monto + comision) <= saldo:
        saldo -= (monto + comision)
        historial.append(f"Retiro: -${monto} (Comisión: -${comision})")
        print(f"Retiro exitoso. Comisión cobrada: ${comision}. Nuevo saldo: ${saldo}")
    else:
        print("Monto inválido o fondos insuficientes.")
    return saldo, historial

def ahorro_programado(saldo, historial):
     while True:
        ahorro = float(input("Ingrese el monto a ahorrar: "))               # Solicita un monto a retirar
        if ahorro <= 0:                                                     # Verifica que sea positivo
            print("El monto debe ser positivo.")                           # Muestra un mensaje de error
            continue                                         
        if ahorro > saldo:                                                  # Verifica que haya suficiente saldo
            print("Fondos insuficientes.")                                 # Muestra un mensaje de error
        saldo -= ahorro                                                     # Resta el monto retirado al saldo
        historial.append(f"Retiro: -${ahorro} su saldo es: ${saldo}")       # Registra la transacción en el historial
        print(f"Retiro exitoso. Su nuevo saldo es: ${saldo}")              # Muestra un mensaje de confirmación
        return saldo, historial     
#Menú principal
def menu(saldo, pin_correcto, historial):
    menu_activo = True                                                                                                                   # Controla el menu
    while menu_activo:                                                                                                                   # Bucle principal del menu
        print("\n----- Menú Principal -----")                                                                                            # Encabezado del menu
        
        opciones = ["Consultar saldo", "Depositar dinero", "Retirar dinero", "Cambiar PIN", "Ver historial de transacciones", "Salir", "ahorro programado"]   # Lista de opciones
        for i in range(len(opciones)):                                                                                                   # Recorre las opciones con el for
            print(f"{i+1}. {opciones[i]}")                               # Muestra cada opcion numerada
        
        opcion = input("Seleccione una opcion: ")                        # Solicita la opcion del usuario

        if opcion == "1":                                                # Consulta el saldo
            consultar_saldo(saldo)
        elif opcion == "2":                                              # Deposita el dinero
            saldo, historial = depositar(saldo, historial)
        elif opcion == "3":                                              # Retira el dinero
            saldo, historial = retirar(saldo, historial)
        elif opcion == "4":                                              # Cambio del PIN
            pin_correcto = cambiar_pin(pin_correcto)
        elif opcion == "5":                                              # Ver historial
            mostrar_historial(historial)
        elif opcion == "6":
            ahorro = (saldo,historial)
        elif opcion == "7":                                              # Salir
            print("Gracias por usar el cajero automatico. ¡Hasta Pronto!.")
            menu_activo = False                                          # Terminamos el menu
        else:                                                            # Opcion invalida
            print("Opcion invalida. Intentelo nuevamente.")
    return saldo, pin_correcto, historial                                # Retorna los valores finales

#Final del programa
if validar_pin(pin_correcto, max_intentos):                                # Validamos el PIN antes de entrar al menu
    saldo, pin_correcto, historial = menu(saldo, pin_correcto, historial)  #Inicia el menu
    
    
    #Falta: Que la contraseña sea la nueva que cambiamos al salir del programa y volver a entrar(reemplazo de contraseña definitiva)
    
    
    