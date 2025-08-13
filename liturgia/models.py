# apps/liturgia/models.py
from django.db import models

class TempoLiturgico(models.Model):
    nome = models.CharField(max_length=50)
    cor = models.CharField(max_length=30)
    descricao = models.TextField()
    inicio = models.DateField()
    fim = models.DateField()
    
    class Meta:
        verbose_name = "Tempo Litúrgico"
        verbose_name_plural = "Tempos Litúrgicos"

    def __str__(self):
        return self.nome

class Missa(models.Model):
    horario = models.TimeField()
    dia_semana = models.CharField(max_length=15)
    descricao = models.CharField(max_length=100, blank=True)
    tipo = models.CharField(max_length=50, blank=True)  # (Ex: Solene, Família, etc.)
    local = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Missa"
        verbose_name_plural = "Missas"
        ordering = ['dia_semana', 'horario']

    def __str__(self):
        return f"{self.get_dia_semana_display()} {self.horario}"

class DiaLiturgico(models.Model):
    CORES_LITURGICAS = (
        ('VERDE', 'Verde'),
        ('ROXO', 'Roxo'),
        ('BRANCO', 'Branco'),
        ('VERMELHO', 'Vermelho'),
        ('ROSA', 'Rosa'),
        ('DOURADO', 'Dourado'),
    )
    
    data = models.DateField(unique=True)
    nome = models.CharField(max_length=200)
    cor = models.CharField(max_length=10, choices=CORES_LITURGICAS)
    tempo_liturgico = models.ForeignKey(TempoLiturgico, on_delete=models.PROTECT)
    leitura1 = models.TextField("Primeira Leitura", blank=True)
    salmo = models.TextField(blank=True)
    leitura2 = models.TextField("Segunda Leitura", blank=True)
    evangelho = models.TextField(blank=True)
    santos_do_dia = models.TextField("Santos do Dia", blank=True)
    
    class Meta:
        verbose_name = "Dia Litúrgico"
        verbose_name_plural = "Dias Litúrgicos"
        ordering = ['data']

    def __str__(self):
        return f"{self.data} - {self.nome}"