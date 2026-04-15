from django.core.validators import RegexValidator
from django.db import models


class Setting(models.Model):
    STATUS = (
        ('True', 'Evet'),
        ('False', 'Hayır'),
    )

    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Telefon numarası '+999999999' biçiminde olmalıdır. En fazla 15 rakam girilmelidir.",
    )

    # General / SEO
    title = models.CharField(
        max_length=150,
        verbose_name='Site Başlığı',
        help_text='Sitenin ana başlığı (SEO için kullanılır)',
    )
    keywords = models.CharField(
        max_length=255,
        verbose_name='Anahtar Kelimeler',
        help_text='Virgülle ayrılmış anahtar kelimeler (SEO)',
    )
    description = models.CharField(
        max_length=255,
        verbose_name='Açıklama',
        help_text='Site açıklaması (SEO meta description)',
    )
    company = models.CharField(
        max_length=50,
        verbose_name='Şirket Adı',
    )
    icon = models.ImageField(
        blank=True,
        upload_to='images/',
        verbose_name='Site İkonu',
        help_text='Site faviconu / logosu',
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS,
        default='True',
        verbose_name='Durum',
        help_text='Sitenin aktif olup olmadığını belirler',
    )

    # Contact Information
    address = models.CharField(
        blank=True,
        default='',
        max_length=150,
        verbose_name='Adres',
    )
    phone = models.CharField(
        blank=True,
        default='',
        max_length=15,
        validators=[phone_regex],
        verbose_name='Telefon',
        help_text="'+999999999' biçiminde, en fazla 15 rakam",
    )
    fax = models.CharField(
        blank=True,
        default='',
        max_length=15,
        validators=[phone_regex],
        verbose_name='Faks',
        help_text="'+999999999' biçiminde, en fazla 15 rakam",
    )
    email = models.EmailField(
        blank=True,
        default='',
        max_length=254,
        verbose_name='E-posta',
        help_text='İletişim e-posta adresi',
    )
    contact = models.CharField(
        blank=True,
        default='',
        max_length=50,
        verbose_name='İletişim Kişisi',
        help_text='İletişim sorumlusunun adı',
    )

    # SMTP Configuration
    smtp_server = models.CharField(
        blank=True,
        default='',
        max_length=100,
        verbose_name='SMTP Sunucusu',
        help_text='Örn: smtp.gmail.com',
    )
    smtp_email = models.EmailField(
        blank=True,
        default='',
        max_length=254,
        verbose_name='SMTP E-posta',
        help_text='E-posta göndermek için kullanılacak adres',
    )
    smtp_password = models.CharField(
        blank=True,
        default='',
        max_length=150,
        verbose_name='SMTP Şifre',
    )
    smtp_port = models.CharField(
        blank=True,
        default='',
        max_length=5,
        verbose_name='SMTP Port',
        help_text='Örn: 587 veya 465',
    )

    # Social Media
    facebook = models.URLField(
        blank=True,
        default='',
        max_length=200,
        verbose_name='Facebook',
        help_text='Facebook sayfa URL\'si',
    )
    instagram = models.URLField(
        blank=True,
        default='',
        max_length=200,
        verbose_name='Instagram',
        help_text='Instagram profil URL\'si',
    )
    twitter = models.URLField(
        blank=True,
        default='',
        max_length=200,
        verbose_name='Twitter',
        help_text='Twitter profil URL\'si',
    )

    # Content
    aboutus = models.TextField(
        blank=True,
        default='',
        verbose_name='Hakkımızda',
        help_text='Hakkımızda sayfası içeriği (HTML destekler)',
    )
    references = models.TextField(
        blank=True,
        default='',
        verbose_name='Referanslar',
        help_text='Referans bilgileri',
    )

    # Timestamps
    create_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')
    update_at = models.DateTimeField(auto_now=True, verbose_name='Güncellenme Tarihi')

    class Meta:
        verbose_name = 'Site Ayarı'
        verbose_name_plural = 'Site Ayarları'

    def __str__(self):
        return self.title



