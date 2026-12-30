import os
import requests
from django.conf import settings
from django.shortcuts import render

def consultar(request, plantilla, ruta, jwt=False):
    usuario = request.GET.get('usuario', 'admin')
    contexto = {'usuario': usuario}
    filtros = {k: v for k, v in request.GET.items() if k != 'usuario' and v}
    try:
        if jwt:
            r = requests.post(f'{settings.API_URL}/api/jwt/', timeout=15, json={
                'username': os.getenv('JWT_USUARIO'), 'password': os.getenv('JWT_CLAVE')})
            r.raise_for_status()
            token = r.json()['access']
        else:
            token = os.getenv(f'TOKEN_{usuario.upper()}')
        r = requests.get(f'{settings.API_URL}/api/{ruta}', params=filtros, timeout=15,
                         headers={'Authorization': f'Bearer {token}'})
        r.raise_for_status()
        contexto['datos'] = r.json()
    except requests.RequestException as error:
        contexto['error'] = str(error)
    return render(request, plantilla, contexto)

def inicio(request):
    return render(request, 'base.html')

def festivales(request):
    return consultar(request, 'festivales.html', 'festivales/')

def festivales_mejorado(request):
    return consultar(request, 'festivales_mejorado.html', 'festivales/mejorado/')

def artistas(request):
    return consultar(request, 'artistas.html', 'artistas/')

def patrocinadores(request):
    return consultar(request, 'patrocinadores.html', 'patrocinadores/')

def entradas(request):
    return consultar(request, 'entradas.html', 'entradas/', jwt=True)
