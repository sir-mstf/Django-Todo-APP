from django.shortcuts import render
from django.views import View
from django.shortcuts import redirect
from django.views.generic import ListView, CreateView
from django.utils.crypto import get_random_string
from django.http import Http404,HttpResponse, HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import login, logout
from . import forms, models

# Create your views here.


class IndexView(View):

    def get(self, request):
        return render(request, 'accounts/index.html')


class SignupView(View):

    def get(self, request):
        return render(request, 'accounts/sign-up.html', context={'form': forms.SignupForm})

    def post(self, request):
        form = forms.SignupForm(request.POST)
        if form.is_valid():
            new_user = models.User.objects.create(email=form.cleaned_data['email'], username=form.cleaned_data['email']
                                                  , is_active=False, email_activation_code=get_random_string(30))
            new_user.set_password(form.cleaned_data['password'])
            new_user.save()
            return redirect('task-list')
        else:
            return render(request, 'accounts/sign-up.html', {'form': form})


class ActivateAccount(View):
    model = models.User

    def get(self, request, activation_code):
        user = self.model.objects.get(email_activation_code=activation_code)

        if user:
            if not user.is_active:
                user.is_active = True
                user.email_activation_code = get_random_string(30)
                user.save()
                messages.success(request, 'Your account has been activated.')
                return redirect('task-list')
            return HttpResponse('your account has already activated.')

        raise Http404


class LoginView(View):
    form = forms.LoginForm
    template_name = 'accounts/login.html'
    # context_object_name = 'form'

    def get(self, request):
        form = self.form()
        return render(request, context={'form': form}, template_name=self.template_name)

    def post(self, request):
        form = self.form(data=request.POST)
        if form.is_valid():
            user = models.User.objects.filter(email__iexact=form.cleaned_data['email']).first()
            if user:
                if user == self.request.user:
                    return HttpResponseRedirect(redirect_to='task-list', status=404
                                                , reason='You are already logged in.')
                if user.check_password(form.cleaned_data['password']) and user.is_active:
                    login(request, user)
                    return redirect('index')
                form.add_error('email', 'password is not correct or account is not active')
            else:
                form.add_error('email', 'wrong password or username')

        context = {'form': form}
        return render(request, context=context, template_name=self.template_name)


class LogoutView(View):

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponse(status=404, reason='You are not logged in')
        else:
            return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        logout(request)
        return redirect('index')


# def test(request):
#     return HttpResponse('test')

