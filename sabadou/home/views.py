from django.shortcuts import render

def home(request):
    return render(request, 'home/index.html')
# Create your views here.

def contato(request):
    nome = request.POST.get("nome", "").strip()
    email = request.POST.get("email", "").strip()
    contexto = {"nomeCompleto": nome, "email": email}
    return render(request, "home/contato.html", contexto)