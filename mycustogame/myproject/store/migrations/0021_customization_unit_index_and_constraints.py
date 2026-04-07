import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0020_rename_images_productimage_image'),
    ]

    operations = [
        migrations.AlterField(
            model_name='customization',
            name='order_item',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='customizations', to='store.orderitem'),
        ),
        migrations.AddField(
            model_name='customization',
            name='unit_index',
            field=models.PositiveIntegerField(default=1),
        ),
        migrations.AddConstraint(
            model_name='customization',
            constraint=models.UniqueConstraint(fields=('order_item', 'unit_index'), name='unique_customization_per_order_item_unit'),
        ),
    ]
