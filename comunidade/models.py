from django.db import models
from django.contrib.auth.models import User

class Membro(models.Model):
    ESTADO_CIVIL = (
        ('S', 'Solteiro(a)'),
        ('C', 'Casado(a)'),
        ('D', 'Divorciado(a)'),
        ('V', 'Viúvo(a)'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nome_completo = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    estado_civil = models.CharField(max_length=1, choices=ESTADO_CIVIL)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()
    endereco = models.TextField()
    data_batismo = models.DateField(null=True, blank=True)
    foto = models.ImageField(upload_to='membros/', null=True, blank=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Membro"
        verbose_name_plural = "Membros"

    def __str__(self):
        return self.nome_completo

class Ministerio(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    responsavel = models.ForeignKey(Membro, on_delete=models.SET_NULL, null=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Ministério"
        verbose_name_plural = "Ministérios"

    def __str__(self):
        return self.nome

class MembroMinisterio(models.Model):
    membro = models.ForeignKey(Membro, on_delete=models.CASCADE)
    ministerio = models.ForeignKey(Ministerio, on_delete=models.CASCADE)
    data_entrada = models.DateField(auto_now_add=True)
    cargo = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = "Membro em Ministério"
        verbose_name_plural = "Membros em Ministérios"
        unique_together = ('membro', 'ministerio')

    def __str__(self):
        return f"{self.membro} no {self.ministerio}"