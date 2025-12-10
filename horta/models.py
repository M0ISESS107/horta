from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    TIPOS=[('coordenador','Coordenador'),('voluntario','Voluntário')]
    tipo=models.CharField(max_length=20, choices=TIPOS)

class Canteiro(models.Model):
    tipo_planta=models.CharField(max_length=100)
    data_plantio=models.DateField()
    previsao_colheita=models.DateField(null=True, blank=True)

class Mutirao(models.Model):
    data=models.DateField()
    atividades=models.TextField()

class PresencaMutirao(models.Model):
    mutirao=models.ForeignKey(Mutirao, on_delete=models.CASCADE)
    usuario=models.ForeignKey(Usuario, on_delete=models.CASCADE)
    presenca=models.BooleanField()
    class Meta:
        unique_together=(('mutirao','usuario'),)

class Producao(models.Model):
    canteiro=models.ForeignKey(Canteiro, on_delete=models.CASCADE)
    data_colheita=models.DateField()
    quantidade_colhida=models.DecimalField(max_digits=10, decimal_places=2)
    familias_beneficiadas=models.IntegerField()

class Relatorio(models.Model):
    producao=models.ForeignKey(Producao, on_delete=models.CASCADE)
    data_geracao=models.DateTimeField()
    dados_nutricionais=models.TextField()
    dados_ambientais=models.TextField()
