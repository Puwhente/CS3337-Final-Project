from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('bookMng', '0010_bookrating'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='mainmenu',
            options={'ordering': ['display_order', 'id']},
        ),
        migrations.AddField(
            model_name='mainmenu',
            name='display_order',
            field=models.PositiveIntegerField(default=0),
        ),
    ]