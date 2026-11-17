from django.http import HttpResponseForbidden, HttpResponseRedirect
from django.views import View
from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from . import models, forms

# Create your views here.


class TaskListView(LoginRequiredMixin, ListView):
    model = models.Todo
    context_object_name = 'todo_list'
    template_name = 'tasks/task-list.html'
    paginate_by = 1

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(owner=self.request.user)
        return queryset

    # def dispatch(self, request, *args, **kwargs):
    #     if not request.user.is_authenticated:
    #         return HttpResponseRedirect(redirect_to='../accounts/login',
    #                                     reason='you are not allowed to access this page')
    #     else:
    #         return super().dispatch(request, *args, **kwargs)
    #     if self.request.user.is_authenticated:
    #         return queryset.filter(user=self.request.user)
    #     return queryset
        # else:
            # queryset = None
            # return queryset
        # else:
            # queryset = queryset.filter(owner=self.request.user)


    # def get_queryset(self):
    #     self.queryset = self.model.objects.all()
    #     return self.queryset


class MakeTaskView(LoginRequiredMixin, CreateView):
    model = models.Todo
    # context_object_name = 'todo'
    template_name = 'tasks/make-task.html'
    success_url = '/tasks'
    form_class = forms.TaskForm

    def form_valid(self, form):
        object = form.save(commit=False)
        object.owner = self.request.user
        object.save()
        return super().form_valid(form)


class DetailTaskView(LoginRequiredMixin, DetailView):
    model = models.Todo
    permission_required = 'is_owner'
    template_name = 'tasks/detail-task.html'
    context_object_name = 'task'


class UpdateTaskView(LoginRequiredMixin, UpdateView):
    model = models.Todo
    form_class = forms.TaskForm
    context_object_name = 'task'
    template_name = 'tasks/update-task.html'
    success_url = '/tasks'

    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        if self.object.owner != self.request.user:
            return HttpResponseForbidden('yor are not allowed to change this task')
        else:
            return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        object = form.save(commit=False)
        return super().form_valid(form)


# class DeleteTaskView(LoginRequiredMixin, DeleteView):
#     model = models.Todo
#     success_url = 'task-list'
#     context_object_name = 'task'
#     template_name = ''


class DeleteTaskView(LoginRequiredMixin, DeleteView):
    model = models.Todo
    template_name = 'tasks/delete-confirmation.html'
    context_object_name = 'task'
    success_url = '/tasks'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if request.user != obj.owner:
            return HttpResponseForbidden()
        else:
            return super().dispatch(request, *args, **kwargs)


