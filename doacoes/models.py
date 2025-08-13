# apps/doacoes/models.py
from django.db import models

from comunidade.models import Membro

class Dizimo(models.Model):
    TIPOS_DOACAO = (
        ('DIZIMO', 'Dízimo'),
        ('OFERTA', 'Oferta'),
        ('DOACAO', 'Doação'),
        ('OUTRO', 'Outro'),
    )
    
    membro = models.ForeignKey(Membro, on_delete=models.SET_NULL, null=True, blank=True)
    tipo = models.CharField(max_length=10, choices=TIPOS_DOACAO)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateField()
    forma_pagamento = models.CharField(max_length=50)
    observacao = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Dízimo/Oferta"
        verbose_name_plural = "Dízimos/Ofertas"
        ordering = ['-data']

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.valor} ({self.data})"

class Caixa(models.Model):
    data_abertura = models.DateTimeField(auto_now_add=True)
    data_fechamento = models.DateTimeField(null=True, blank=True)
    valor_inicial = models.DecimalField(max_digits=10, decimal_places=2)
    valor_final = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    responsavel = models.CharField(max_length=100)
    observacoes = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Caixa"
        verbose_name_plural = "Caixas"
        ordering = ['-data_abertura']

    def __str__(self):
        return f"Caixa {self.data_abertura.date()}"