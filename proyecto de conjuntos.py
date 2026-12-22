estudiantes = set()

def registrar(iterable, estudiante):
     if estudiante not in iterable:
         iterable.add(estudiante)
         return f'has agregado el estudiante {estudiante} con exito'
     else:
         return f'el estudiante {estudiante} ya esta en la lista'
     
def registrar_varios(iterable, varios_estudiantes):
    iterable.update(varios_estudiantes)
    return f'la lista quedo: {iterable}'

def eliminar_estudiante(iterable, estudiante):
    if estudiante in iterable:
        iterable.remove(estudiante)
        return f'su estudiante {estudiante} fue eliminado con exito'
    else:
        return f'el estudiante {estudiante} no esta en la lista'

while True:
    print('1 agregar\n2 agregar vario estudiantes\n3 eliminar estudiante\n4 ver todos los estudiantes\n5 salir')
    opcion = input('ingrese una opcion:').strip()
    if opcion == '5':
        break
    elif opcion == '1':
        estudiante = input('ingrese el estudiante:').strip()
        print(registrar(estudiantes, estudiante))
    elif opcion == '2':
        print(registrar_varios(estudiantes, ('pedro','sofia')))
    elif opcion == '3':
        estudiante_a_eliminar = input('ingrese el estudiante a eliminar:').strip()
        print(eliminar_estudiante(estudiantes, estudiante_a_eliminar))
    elif opcion == '4':
        print(estudiantes)
    else:
        print('solo ingrese la opciones disponible')