from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from todo.models import Task, Tag


class TaskListView(ListView):
    queryset = Task.objects.prefetch_related('tags')
    context_object_name = 'tasks'
    template_name = "todo/task_list.html"


class TaskCreateView(CreateView):
    model = Task
    fields = "__all__"
    success_url = reverse_lazy('todo:task_list')


class TaskUpdateView(UpdateView):
    model = Task
    fields = "__all__"
    success_url = reverse_lazy('todo:task_list')


class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy('todo:task_list')


class TagListView(ListView):
    model = Tag
    context_object_name = 'tags'
    template_name = "todo/tag_list.html"


class TagCreateView(CreateView):
    model = Tag
    fields = "__all__"
    success_url = reverse_lazy('todo:tag_list')


class TagUpdateView(UpdateView):
    model = Tag
    fields = "__all__"
    success_url = reverse_lazy('todo:tag_list')


class TagDeleteView(DeleteView):
    model = Tag
    success_url = reverse_lazy('todo:tag_list')


class IsDoneView(View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.is_done = not task.is_done
        task.save()
        return redirect("todo:task_list")
