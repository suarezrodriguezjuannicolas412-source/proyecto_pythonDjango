from django.contrib import messages
from django.db import connection
from django.shortcuts import render, redirect

def RegistarAmbiente(request):
    if request.method == 'POST':
        ###Validacion de datos del frontend###
        if request.POST.get('nombre') and request.POST.get('tipo') and request.POST.get('observacion'):
            ###DEFINICION VARIABLES###
            nombre = request.POST.get('nombre')
            tipo = request.POST.get('tipo')
            observacion = request.POST.get('observacion')
            ###CONEXION A BASE DE DATOS###
            try:
                insertar = connection.cursor()
                insertar.execute("CALL sp_insertarambiente(%s, %s, %s)",[nombre, tipo, observacion])
                messages.success(request, "Ambiente de Formacion registrado correctamente")
            except Exception as e:
                messages.error(request, "Ocurrio un error en el sistema. Intentelo mas tarde")
            return render(request, 'Ambientes/ListarAmbientes.html')
    else:
        return render(request,'Ambientes/RegistrarAmbiente.html')
    
###CONSULTAR AMBIENTES DE FORMACION###
def ListarAmbientes(request):
    try:
        listadoAmbientes = connection.cursor()
        listadoAmbientes.execute("CALL sp_listarambientes()")
    except Exception as e:
        messages.error(request, "Ocurrio un error en el sistema")
        return render(request, 'Ambientes/ListarAmbientes.html')  
    return render(request, 'Ambientes/ListarAmbientes.html',
                      {'ambientes': listadoAmbientes})
    
##ELIMINAR UN AMBIENTE DE FORMACION EN EL SISTEMA##
def EliminarAmbiente(request):
    print("Esta entrando en la funcion eliminar")
    if request.method == 'POST':
        try:
            eliminar = connection.cursor()
            eliminar.execute('CALL sp_eliminarambiente(%s)', [request.POST.get('id')])
            messages.success(request, "Ambiente de Formacion eliminado correctamente")
        except Exception as e:
            messages.error(request, f"Ocurrio un error en el sistema: { e }")
        return redirect('/Ambientes/ListarAmbientes')
    
###EDITAR UN AMBIENTE DE FORMACION EN EL SISTEMA###
def ActualizarAmbiente(request, id_ambiente):
    if request.method == 'POST':
        try:
            actualizar = connection.cursor()
            actualizar.execute("CALL sp_actualizarambiente(%s, %s, %s, %s)",
                               [id_ambiente,request.POST.get('nombre'),
                                request.POST.get('tipo'),
                                request.POST.get('observacion')])
            messages.success(request, "Ambiente actualizado correctamente")
        except Exception as e:
            messages.error(request, "Surgio un error en el sistema. Intentalo mas tarde")
        return redirect('/Ambientes/ListarAmbientes')
    else:
        try:
            consulta = connection.cursor()
            consulta.execute('CALL sp_consultarambiente(%s)',[id_ambiente])
            return render(request,'Ambientes/ActualizarAmbiente.html',{'ambiente': consulta})
        except Exception as e:
            messages.error(request,"Error en el sistema")
            return redirect('/Ambientes/ListarAmbientes')
        