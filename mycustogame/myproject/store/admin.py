from django.contrib import admin
from .models import Product, Order, OrderItem, CustomForm, CustomFormField, Customization, CustomizationFile, ProductImage
from django.utils.html import format_html

class ProductImageInline(admin.TabularInline):  # albo StackedInline
    model = ProductImage
    extra = 1
    fields = ('image', 'preview')
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px;" />', obj.image.url)
        return "—"

# Rejestracja prostych modeli
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'price']  # możesz dodać więcej, jeśli chcesz
    fields = ['title', 'category', 'price', 'promo_price', 'downloadable_file', 'image', 'custom_form', 'short_description', 'description', ]
    inlines = [ProductImageInline]


admin.site.register(OrderItem)  # OrderItem sam w sobie

# Konfiguracja Order z dekoratorem
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ['product', 'quantity', 'ready_file', 'get_customer']
    readonly_fields = ['get_customer']

    def get_customer(self, obj):
        return f"{obj.order.name} ({obj.order.email})"

    get_customer.short_description = "Klient"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'is_paid', 'created', 'status']
    list_filter = ['is_paid', 'status']
    search_fields = ['name', 'email']
    inlines = [OrderItemInline]
    list_editable = ['status', 'is_paid']

class CustomFormFieldInline(admin.TabularInline):
    model = CustomFormField
    extra = 1

@admin.register(CustomForm)
class CustomFormAdmin(admin.ModelAdmin):
    inlines = [CustomFormFieldInline]

class CustomizationFileInline(admin.TabularInline):
    model = CustomizationFile
    extra = 0

@admin.register(Customization)
class CustomizationAdmin(admin.ModelAdmin):
    list_display = ['order_item', 'form', 'sent']
    readonly_fields = ['form', 'order_item']
    inlines = [CustomizationFileInline]


    def file_1_link(self, obj):
        if obj.file_1:
            return format_html('<a href="{}" target="_blank">{}</a>', obj.file_1.url, obj.file_1.name)
        return "—"

    file_1_link.short_description = "Załączony plik"


