from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from members.models import Member
from django.urls import reverse_lazy

# Create your views here.


class MemberListView(ListView):
    template_name ="members.html"
    model= Member
    context_object_name = 'members'
    paginate_by = 4


    


def home(request):
    return HttpResponse("Welcome to Home Page")
def base(request):
    return render(request, 'base.html')

def abc(request):
    return render(request, 'abc.html') 

def member(request):
    return render(request, 'members.html') 

    def get_queryset(self):
        queryset = Member.objects.all()

        member_query = self.request.GET.get('type')

        if  member_query:
            queryset = queryset.filter(member_type = member_query)

            return queryset


           

class MemberDetailView(DetailView):
    template_name = "member_detail.html"
    model=Member
    context_object_name = 'member'


class MemberCreateView(CreateView):
    template_name = 'member_form.html' 
    model = Member
    fields =['member_type','name','designation','department','email','phone','photo']
    success_url = reverse_lazy('members')
    

class MemberUpdateView(UpdateView):
    template_name = 'member_form.html' 
    model = Member
    fields =['member_type','name','designation','department','email','phone','photo'] 


class MemberDeleteView(DeleteView):
    template_name = 'member_confirm_delete.html' 
    model = Member
    success_url = reverse_lazy('members')
