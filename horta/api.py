from rest_framework import viewsets
from .models import *
from .serializers import *

class UsuarioViewSet(viewsets.ModelViewSet): queryset=Usuario.objects.all(); serializer_class=UsuarioSerializer
class CanteiroViewSet(viewsets.ModelViewSet): queryset=Canteiro.objects.all(); serializer_class=CanteiroSerializer
class MutiraoViewSet(viewsets.ModelViewSet): queryset=Mutirao.objects.all(); serializer_class=MutiraoSerializer
class PresencaViewSet(viewsets.ModelViewSet): queryset=PresencaMutirao.objects.all(); serializer_class=PresencaSerializer
class ProducaoViewSet(viewsets.ModelViewSet): queryset=Producao.objects.all(); serializer_class=ProducaoSerializer
class RelatorioViewSet(viewsets.ModelViewSet): queryset=Relatorio.objects.all(); serializer_class=RelatorioSerializer
