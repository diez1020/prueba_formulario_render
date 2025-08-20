from django.shortcuts import render
from django.conf import settings
from django.core.mail import send_mail
# Create your views here.
def contacto(request):
    if request.method == 'POST':
        subject = request.POST['asunto']
        message = request.POST['mensaje'] + '\n correo: ' + request.POST['email']
        from_email = settings.EMAIL_HOST_USER
        recipient_list = ['diez10020@gmail.com']

        send_mail(subject, message, from_email, recipient_list)
        return render(request, 'respuesta.html')
    return render(request, 'formulario.html')