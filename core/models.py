from django.db import models

class Paroquia(models.Model):
    nome = models.CharField("Nome da Paróquia", max_length=100)
    diocese = models.CharField(max_length=100)
    endereco = models.TextField()
    telefone = models.CharField(max_length=20)
    email = models.EmailField()
    site = models.URLField(blank=True)
    logo = models.ImageField(upload_to='paroquia/', null=True, blank=True)
    
    class Meta:
        verbose_name = "Paróquia"
        verbose_name_plural = "Paróquias"

    def __str__(self):
        return self.nome

class Clero(models.Model):
    TIPOS_CLERO = (
        ('PADRE', 'Padre'),
        ('DIACONO', 'Diácono'),
        ('BISPO', 'Bispo'),
        ('OUTRO', 'Outro'),
    )
    
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPOS_CLERO)
    data_ordenacao = models.DateField("Data de Ordenação")
    responsabilidade = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='clero/', null=True, blank=True)
    biografia = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Membro do Clero"
        verbose_name_plural = "Membros do Clero"

    def __str__(self):
        return f"{self.get_tipo_display()} {self.nome}"