from django.db import models

from comunidade.models import Membro


class Batismo(models.Model):
    membro = models.ForeignKey(Membro, on_delete=models.CASCADE)
    data = models.DateField()
    padre = models.CharField(max_length=100)
    padrinho = models.CharField(max_length=100)
    madrinha = models.CharField(max_length=100)
    livro = models.CharField(max_length=10)
    folha = models.CharField(max_length=10)
    observacoes = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Batismo"
        verbose_name_plural = "Batismos"

    def __str__(self):
        return f"Batismo de {self.membro} em {self.data}"

class Eucaristia(models.Model):
    membro = models.ForeignKey(Membro, on_delete=models.CASCADE)
    data_primeira_comunhao = models.DateField()
    local = models.CharField(max_length=100)
    celebrante = models.CharField(max_length=100)
    livro = models.CharField(max_length=10, blank=True)
    folha = models.CharField(max_length=10, blank=True)
    
    class Meta:
        verbose_name = "Eucaristia"
        verbose_name_plural = "Eucaristias"

    def __str__(self):
        return f"Primeira Eucaristia de {self.membro}"

class Crisma(models.Model):
    membro = models.ForeignKey(Membro, on_delete=models.CASCADE)
    data = models.DateField()
    bispo = models.CharField(max_length=100)
    padrinho_madrinha = models.CharField(max_length=100)
    livro = models.CharField(max_length=10)
    folha = models.CharField(max_length=10)
    
    class Meta:
        verbose_name = "Crisma"
        verbose_name_plural = "Crismas"

    def __str__(self):
        return f"Crisma de {self.membro} em {self.data}"