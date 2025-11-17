from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Study
from .forms import StudyForm

class StudyListView(ListView):
    model = Study
    template_name = 'studies/study_list.html'
    context_object_name = 'studies'

class StudyCreateView(CreateView):
    model = Study
    form_class = StudyForm
    template_name = 'studies/study_form.html'
    success_url = reverse_lazy('study_list')

class StudyUpdateView(UpdateView):
    model = Study
    form_class = StudyForm
    template_name = 'studies/study_form.html'
    success_url = reverse_lazy('study_list')

class StudyDeleteView(DeleteView):
    model = Study
    template_name = 'studies/study_delete.html'
    success_url = reverse_lazy('study_list')

class StudyDetailView(DetailView):
    model = Study
    template_name = 'studies/study_detail.html'
