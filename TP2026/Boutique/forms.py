from django import forms 
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm 
from django.contrib.auth.models import User
from .models import Client, Produit,Commande,Detail

class ClientForm(forms.Form):
    ncli = forms.CharField(label="Numéro Client",max_length=20)
    nom = forms.CharField(label="Nom Complet",max_length=100)
    adresse =forms.CharField(label="Adresse",max_length=200)
    localite = forms.CharField(label="ville",max_length=100)
    cat = forms.CharField(label="Catégorie",max_length=2,required= False)
    compte = forms.DecimalField(label="Solde Compte",max_digits=10,decimal_places=2)

class ProduitForm(forms.ModelForm):
    class Meta:
        model =Produit
        fields ='__all__'

class CommandeForm(forms.ModelForm):
    class Meta:
        model =Commande
        fields ='__all__'
class DetailForm(forms.ModelForm):
    class Meta:
        model = Detail 
        fields ='__all__'

#s2
class ClientForm1(forms.ModelForm):
    class Meta:
        model = Client 
        fields = '__all__'

#TP5

class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Adresse Email', required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']