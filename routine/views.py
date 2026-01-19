from django.urls import reverse_lazy
from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from routine.models import Routine
from routine.forms import RoutineForm

# Create your views here.



class RoutineListView(ListView):
    template_name ="routine_list.html"
    model= Routine
    context_object_name = 'routine'
    paginate_by = 4

    def get_queryset(self):
        queryset = Routine.objects.all()

        day = self.request.GET.get("day")
        class_name = self.request.GET.get("class")

        if  day:
            queryset = queryset.filter(day = day)
        if class_name :
            queryset = queryset.filter(class_name__icontains = class_name)

            
        return queryset


class RoutineDetailView(DetailView):
    template_name = "routine_detail.html"
    model= Routine
    context_object_name = 'routine'


class RoutineCreateView(CreateView):
    template_name = 'routine_form.html' 
    model = Routine
    form_class = RoutineForm
    success_url = reverse_lazy('routine')
    extra_context = {"page_title": "Add Routine"}

class RoutineUpdateView(UpdateView):
    template_name = 'routine_form.html' 
    model = Routine
    form_class = RoutineForm
    success_url = reverse_lazy('routine')
    extra_context = {"page_title": "Edit Routine"}


class RoutineDeleteView(DeleteView):
    template_name = 'routine_confirm_delete.html' 
    model = Routine
    success_url = reverse_lazy('routine') 
