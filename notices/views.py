from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import Notice
from django.urls import reverse_lazy

# Create your views here.



# Create your views here.
class NoticeListView(ListView):
    template_name = "notice.html"
    model= Notice
    context_object_name = 'notices'
    paginate_by = 3



class NoticeDetailView(DetailView):
    template_name = "notice_detail.html"
    model= Notice
    context_object_name = 'notice'



class NoticeCreateView(CreateView):
    template_name = "notice_form.html"
    model = Notice
    fields =['notice_type','department_type','name','photo',]
    success_url = reverse_lazy('notices')
     


class NoticeUpdateView(UpdateView):
    template_name = "notice_form.html"
    model= Notice
    fields =['notice_type','department_type','name','photo',]
    success_url = reverse_lazy('notice')
    
     

class NoticeDeleteView(DeleteView):
    template_name = "notice_confirm_delete.html"
    model = Notice
    context_object_name = 'notice'
    success_url = reverse_lazy('notices')