from django.shortcuts import render


def site_user_component(request):
    context = {
        'current_user': request.user
    }

    return render(request, 'user_component.html', context)

# Create your views here.
