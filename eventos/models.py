# apps/eventos/models.py
from django.db import models

from core.models import Clero

class Evento(models.Model):
    TIPOS_EVENTO = (
        ('RETIRO', 'Retiro'),
        ('ENCONTRO', 'Encontro'),
        ('PALESTRA', 'Palestra'),
        ('FESTA', 'Festa'),
        ('OUTRO', 'Outro'),
    )
    
    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=10, choices=TIPOS_EVENTO)
    descricao = models.TextField()
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    local = models.CharField(max_length=200)
    responsavel = models.ForeignKey(Clero, on_delete=models.SET_NULL, null=True)
    imagem = models.ImageField(upload_to='eventos/', null=True, blank=True)
    publico_alvo = models.CharField(max_length=100)
    valor_inscricao = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    vagas = models.PositiveIntegerField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"
        ordering = ['data_inicio']

    def __str__(self):
        return self.titulo

class InscricaoEvento(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    data_inscricao = models.DateTimeField(auto_now_add=True)
    presente = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Inscrição em Evento"
        verbose_name_plural = "Inscrições em Eventos"

    def __str__(self):
        return f"{self.nome} - {self.evento}"