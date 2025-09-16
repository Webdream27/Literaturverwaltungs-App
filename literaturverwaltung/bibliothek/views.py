from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from .models import Buch
from .forms.forms import BuchForm

class BuchListView(ListView):
    model               = Buch
    template_name       = "bibliothek/liste.html"
    context_object_name = "buecher"

class BuchCreateView(CreateView):
    model          = Buch
    form_class     = BuchForm
    template_name  = "bibliothek/formular.html"
    success_url    = reverse_lazy("buch_liste")

class BuchUpdateView(UpdateView):
    model          = Buch
    form_class     = BuchForm
    template_name  = "bibliothek/formular.html"
    success_url    = reverse_lazy("buch_liste")




# Create your views here.
