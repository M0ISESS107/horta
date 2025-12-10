from django.shortcuts import render

def index(request):
    return render(request, "horta/index.html")

def login_page(request):
    return render(request, "horta/login.html")

def canteiros(request):
    return render(request, "horta/canteiros.html")

def mutiroes(request):
    return render(request, "horta/mutiroes.html")

def producoes(request):
    return render(request, "horta/producoes.html")

def relatorios(request):
    return render(request, "horta/relatorios.html")
