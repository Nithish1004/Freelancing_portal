from django.shortcuts import render, HttpResponse
from django.views.generic import ListView, DetailView
from jobs.models import Freelancer

# Create your views here.
def index(request):
    return HttpResponse('<h1> Hello </h1>')

class FreelancerListView(ListView):
    model = Freelancer
    template_name = "jobs/freelancer_list.html"

# def freelancer_list(request):
#     freelancer = Freelancer.objects.all()
#     context = {
#         'freelancers' : freelancer
#     }
#     return render

class FreelancerDetailView(DetailView):
    model = Freelancer
    template_name = "jobs/freelancer_detail.html"

# def freelancer_detail(request, pk):
#     freelancer = Freelancer.objects.get(pk=pk)
#     context = {
#         'freelancer' : freelancer
#     }
#     return render