juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

def stock_plataforma(plataforma):
    total_stock = 0
    plat_buscar = plataforma.strip().lower()
    for codigo, datos in juegos.items():
        if datos[1].lower() == plat_buscar:
            if codigo in inventario:
                total_stock += inventario[codigo][1]
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            if codigo in juegos:
                titulo = juegos[codigo][0]
                resultados.append(f"{titulo}--{codigo}")
    if len(resultados) > 0:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio):
    cod_upper = codigo.upper()
    if cod_upper in inventario:
        inventario[cod_upper][0] = nuevo_precio
        return True
    return False

def eliminar_juego(codigo):
    cod_upper = codigo.upper()
    if cod_upper in juegos:
        del juegos[cod_upper]
        if cod_upper in inventario:
            del inventario[cod_upper]
        return True
    return False

def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if codigo.upper() in juegos:
        return False
    return True

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_plataforma(plataforma):
    return plataforma.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_clasificacion(clasificacion):
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ['s', 'n']

def validar_editor(editor):
    return editor.strip() != ""

def validar_precio(precio):
    try:
        p = int(precio)
        return p > 0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        s = int(stock)
        return s >= 0
    except ValueError:
        return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    cod_upper = codigo.upper()
    if cod_upper in juegos:
        return False
    juegos[cod_upper] = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inventario[cod_upper] = [precio, stock]
    return True

while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    
    opcion = input("Ingrese opción: ")
    
    if opcion == '1':
        plat = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plat)
        
    elif opcion == '2':
        while True:
            try:
                p_min_str = input("Ingrese precio mínimo: ")
                p_min = int(p_min_str)
                p_max_str = input("Ingrese precio máximo: ")
                p_max = int(p_max_str)
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("El precio mínimo debe ser menor o igual al máximo y ambos mayores o iguales a 0.")
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max)
        
    elif opcion == '3':
        while True:
            cod = input("Ingrese código del juego: ")
            while True:
                try:
                    n_precio = int(input("Ingrese nuevo precio: "))
                    if n_precio > 0:
                        break
                    else:
                        print("El precio debe ser un número entero mayor que cero.")
                except ValueError:
                    print("Debe ingresar un valor entero válido.")
            if actualizar_precio(cod, n_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")
            resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if resp == 'n':
                break
                
    elif opcion == '4':
        c_cod = input("Ingrese código del juego: ")
        c_tit = input("Ingrese título: ")
        c_plat = input("Ingrese plataforma: ")
        c_gen = input("Ingrese género: ")
        c_clas = input("Ingrese clasificación: ")
        c_mult = input("¿Es multiplayer? (s/n): ")
        c_edit = input("Ingrese editor: ")
        c_prec = input("Ingrese precio: ")
        c_stoc = input("Ingrese stock: ")
        
        if not validar_codigo(c_cod):
            print("Error: El código no es válido o ya está registrado.")
        elif not validar_titulo(c_tit):
            print("Error: El título no puede estar vacío.")
        elif not validar_plataforma(c_plat):
            print("Error: La plataforma no puede estar vacía.")
        elif not validar_genero(c_gen):
            print("Error: El género no puede estar vacío.")
        elif not validar_clasificacion(c_clas):
            print("Error: La clasificación debe ser exactamente 'E', 'T' o 'M'.")
        elif not validar_multiplayer(c_mult):
            print("Error: Para multiplayer debe ingresar 's' o 'n'.")
        elif not validar_editor(c_edit):
            print("Error: El editor no puede estar vacío.")
        elif not validar_precio(c_prec):
            print("Error: El precio debe ser un número entero mayor que cero.")
        elif not validar_stock(c_stoc):
            print("Error: El stock debe ser un número entero mayor o igual a cero.")
        else:
            mult_bool = True if c_mult.lower() == 's' else False
            precio_int = int(c_prec)
            stock_int = int(c_stoc)
            if agregar_juego(c_cod, c_tit, c_plat, c_gen, c_clas, mult_bool, c_edit, precio_int, stock_int):
                print("Juego agregado")
            else:
                print("El código ya existe")
                
    elif opcion == '5':
        cod_eliminar = input("Ingrese código del juego: ")
        if eliminar_juego(cod_eliminar):
            print("Juego eliminado")
        else:
            print("El código no existe")
            
    elif opcion == '6':
        print("Programa finalizado.")
        break
    else:
        print("Debe seleccionar una opción válida")