from rest_framework import serializers
from .models import *

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta: model=Usuario; fields='__all__'

class CanteiroSerializer(serializers.ModelSerializer):
    class Meta: model=Canteiro; fields='__all__'

class MutiraoSerializer(serializers.ModelSerializer):
    class Meta: model=Mutirao; fields='__all__'

class PresencaSerializer(serializers.ModelSerializer):
    class Meta: model=PresencaMutirao; fields='__all__'

class ProducaoSerializer(serializers.ModelSerializer):
    class Meta: model=Producao; fields='__all__'

class RelatorioSerializer(serializers.ModelSerializer):
    class Meta: model=Relatorio; fields='__all__'
