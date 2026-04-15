import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Setting',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(help_text='Sitenin ana başlığı (SEO için kullanılır)', max_length=150, verbose_name='Site Başlığı')),
                ('keywords', models.CharField(help_text='Virgülle ayrılmış anahtar kelimeler (SEO)', max_length=255, verbose_name='Anahtar Kelimeler')),
                ('description', models.CharField(help_text='Site açıklaması (SEO meta description)', max_length=255, verbose_name='Açıklama')),
                ('company', models.CharField(max_length=50, verbose_name='Şirket Adı')),
                ('icon', models.ImageField(blank=True, help_text='Site faviconu / logosu', upload_to='images/', verbose_name='Site İkonu')),
                ('status', models.CharField(choices=[('True', 'Evet'), ('False', 'Hayır')], default='True', help_text='Sitenin aktif olup olmadığını belirler', max_length=10, verbose_name='Durum')),
                ('address', models.CharField(blank=True, default='', max_length=150, verbose_name='Adres')),
                ('phone', models.CharField(blank=True, default='', help_text="'+999999999' biçiminde, en fazla 15 rakam", max_length=15, validators=[django.core.validators.RegexValidator(message="Telefon numarası '+999999999' biçiminde olmalıdır. En fazla 15 rakam girilmelidir.", regex='^\\+?1?\\d{9,15}$')], verbose_name='Telefon')),
                ('fax', models.CharField(blank=True, default='', help_text="'+999999999' biçiminde, en fazla 15 rakam", max_length=15, validators=[django.core.validators.RegexValidator(message="Telefon numarası '+999999999' biçiminde olmalıdır. En fazla 15 rakam girilmelidir.", regex='^\\+?1?\\d{9,15}$')], verbose_name='Faks')),
                ('email', models.EmailField(blank=True, default='', help_text='İletişim e-posta adresi', max_length=254, verbose_name='E-posta')),
                ('contact', models.CharField(blank=True, default='', help_text='İletişim sorumlusunun adı', max_length=50, verbose_name='İletişim Kişisi')),
                ('smtp_server', models.CharField(blank=True, default='', help_text='Örn: smtp.gmail.com', max_length=100, verbose_name='SMTP Sunucusu')),
                ('smtp_email', models.EmailField(blank=True, default='', help_text='E-posta göndermek için kullanılacak adres', max_length=254, verbose_name='SMTP E-posta')),
                ('smtp_password', models.CharField(blank=True, default='', max_length=150, verbose_name='SMTP Şifre')),
                ('smtp_port', models.CharField(blank=True, default='', help_text='Örn: 587 veya 465', max_length=5, verbose_name='SMTP Port')),
                ('facebook', models.URLField(blank=True, default='', help_text="Facebook sayfa URL'si", verbose_name='Facebook')),
                ('instagram', models.URLField(blank=True, default='', help_text="Instagram profil URL'si", verbose_name='Instagram')),
                ('twitter', models.URLField(blank=True, default='', help_text="Twitter profil URL'si", verbose_name='Twitter')),
                ('aboutus', models.TextField(blank=True, default='', help_text='Hakkımızda sayfası içeriği (HTML destekler)', verbose_name='Hakkımızda')),
                ('references', models.TextField(blank=True, default='', help_text='Referans bilgileri', verbose_name='Referanslar')),
                ('create_at', models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')),
                ('update_at', models.DateTimeField(auto_now=True, verbose_name='Güncellenme Tarihi')),
            ],
            options={
                'verbose_name': 'Site Ayarı',
                'verbose_name_plural': 'Site Ayarları',
            },
        ),
    ]
