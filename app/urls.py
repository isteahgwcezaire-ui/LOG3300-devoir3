from django.urls import path
from . import views
from .views import ProduitList, ProduitDetail, ProduitCreate, ProduitUpdate, ProduitDelete

urlpatterns = [
    path('', views.home, name='home'),             # page d'accueil
    path('signup/', views.signup, name='signup'),  # inscription

    # CRUD PRODUIT
    path('produits/', ProduitList.as_view(), name='produit_list'),           # liste
    path('produit/<int:pk>/', ProduitDetail.as_view(), name='produit_detail'),  # détail
    path('produit/new/', ProduitCreate.as_view(), name='produit_create'),       # créer
    path('produit/<int:pk>/update/', ProduitUpdate.as_view(), name='produit_update'), # modifier
    path('produit/<int:pk>/delete/', ProduitDelete.as_view(), name='produit_delete'), # supprimer
]