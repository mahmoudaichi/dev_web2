from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.liste_clients, name='clients'),
    path('produits/', views.liste_produits, name='produits'),
    path('commandes/', views.liste_commandes, name='commandes'),
    path('details/', views.liste_details, name='details'),
    
    path('client/ajouter/', views.ajouter_client, name='ajouter_client'),
    path('client/modifier/<str:pk>/', views.modifier_client, name='modifier_client'),
    path('client/supprimer/<str:pk>/', views.supprimer_client, name='supprimer_client'),

    
    path('produit/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('produit/modifier/<str:pk>/', views.modifier_produit, name='modifier_produit'),
    path('produit/supprimer/<str:pk>/', views.supprimer_produit, name='supprimer_produit'),

    path('commande/ajouter/', views.ajouter_commande, name='ajouter_commande'),
    path('commande/modifier/<int:pk>/', views.modifier_commande, name='modifier_commande'),
    path('commande/supprimer/<int:pk>/', views.supprimer_commande, name='supprimer_commande'),


    path('detail/ajouter/', views.ajouter_detail, name='ajouter_detail'),
    path('detail/modifier/<int:ncom>/<str:npro>/', views.modifier_detail, name='modifier_detail'),
    path('detail/supprimer/<int:ncom>/<str:npro>/', views.supprimer_detail, name='supprimer_detail'),
#s2
    path('update/<int:ob>/<str:pk>/<str:pk2>/',views.update ,name="update"),
    path('delete/<int:ob>/<str:pk>/<str:pk2>/',views.delete , name="delete"),

    
    path('register/', views.register, name='register'),
    path('login/', views.connexion, name='connexion'),
    path('logout/', views.deconnexion, name='deconnexion'),
    


]