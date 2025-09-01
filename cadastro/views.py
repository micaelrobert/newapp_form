from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Renderiza a página inicial."""
    return render(request, 'home.html')

def formulario(request):

    if request.method == 'POST':

        nome = request.POST.get('nome_completo')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        data_nascimento = request.POST.get('data_nascimento')


        if not nome or not email or not senha or not data_nascimento:

            contexto = {'erro': 'Todos os campos são obrigatórios.'}
            return render(request, 'formulario.html', contexto)


        contexto_sucesso = {'nome': nome}
        return render(request, 'sucess.html', contexto_sucesso)

    return render(request, 'form.html')
