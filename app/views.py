from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Produit

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

def home(request):
    return render(request, 'home.html')

# LIST
class ProduitList(ListView):
    model = Produit
    template_name = 'produit_list.html'

# DETAIL
class ProduitDetail(DetailView):
    model = Produit
    template_name = 'produit_detail.html'

# CREATE
class ProduitCreate(LoginRequiredMixin, CreateView):
    model = Produit
    fields = ['titre', 'description', 'quantite', 'disponible']
    template_name = 'produit_form.html'
    success_url = reverse_lazy('produit_list')

    def form_valid(self, form):
        form.instance.proprietaire = self.request.user
        return super().form_valid(form)

# UPDATE (sécurité)
class ProduitUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Produit
    fields = ['titre', 'description', 'quantite', 'disponible']
    template_name = 'produit_form.html'

    def test_func(self):
        return self.request.user == self.get_object().proprietaire

# DELETE (sécurité)
class ProduitDelete(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Produit
    template_name = 'produit_confirm_delete.html'
    success_url = reverse_lazy('produit_list')

    def test_func(self):
        return self.request.user == self.get_object().proprietaire










