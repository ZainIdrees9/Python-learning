from django.urls import path
from . import views


app_name = 'inventory'


urlpatterns = [

    # =========================================================
    # PRODUCT URLS
    # =========================================================

    path('', views.product_list, name='product_list'),
    path('add/', views.product_create, name='product_create'),
    path('edit/<int:ProductId>/', views.product_edit, name='product_edit'),
    path('delete/<int:ProductId>/', views.product_delete, name='product_delete'),

    # =========================================================
    # SUPPLIER URLS
    # =========================================================

    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('suppliers/add/', views.supplier_create, name='supplier_create'),
    path(
        'suppliers/<int:SupplierId>/history/',
        views.supplier_transaction_history,
        name='supplier_transaction_history'
    ),

    # =========================================================
    # STOCK URLS
    # =========================================================

    path('stock/', views.stock_entry_list, name='stock_entry_list'),
    path('stock/add/', views.stock_entry_create, name='stock_entry_create'),

    # =========================================================
    # CUSTOMER URLS
    # =========================================================

    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_create, name='customer_create'),
    path(
        'customers/edit/<int:CustomerId>/',
        views.customer_edit,
        name='customer_edit'
    ),
    path(
        'customers/delete/<int:CustomerId>/',
        views.customer_delete,
        name='customer_delete'
    ),
    path(
        'customers/<int:CustomerId>/history/',
        views.customer_transaction_history,
        name='customer_transaction_history'
    ),

    # =========================================================
    # SALES URLS
    # =========================================================

    path('sales/', views.sale_list, name='sale_list'),
    path('sales/add/', views.sale_create, name='sale_create'),
    path('sales/<int:SaleId>/', views.sale_detail, name='sale_detail'),
    path('sales/<int:SaleId>/invoice/', views.sale_invoice, name='sale_invoice'),
    path(
        'sales/<int:SaleId>/invoice/download/',
        views.sale_invoice_download,
        name='sale_invoice_download'
    ),
    path('product-price/', views.product_price, name='product_price'),
    path('barcode-lookup/', views.barcode_lookup, name='barcode_lookup'),

    # =========================================================
    # RETURN URLS
    # =========================================================

    path('sales/<int:SaleId>/return/', views.sale_return_create, name='sale_return_create'),
    path('returns/', views.sale_return_list, name='sale_return_list'),
    path('returns/<int:ReturnId>/', views.sale_return_detail, name='sale_return_detail'),

    # =========================================================
    # REPORT URLS
    # =========================================================

    path('reports/daily/', views.daily_sales_report, name='daily_sales_report'),
    path('reports/monthly/', views.monthly_sales_report, name='monthly_sales_report'),
    path('reports/yearly/', views.yearly_sales_report, name='yearly_sales_report'),
    path('reports/inventory/', views.inventory_report, name='inventory_report'),
    path('reports/profit-loss/', views.profit_loss_report, name='profit_loss_report'),
    path('invoice-lookup/', views.invoice_lookup, name='invoice_lookup'),

    # =========================================================
    # STOCK HISTORY
    # =========================================================

    path('stock-history/', views.stock_history, name='stock_history'),

    # =========================================================
    # ACTIVITY LOG
    # =========================================================

    path('activity-log/', views.activity_log_list, name='activity_log'),

    # =========================================================
    # BACKUP
    # =========================================================

    path('backup/', views.backup_page, name='backup_page'),
    path('backup/download/', views.admin_backup, name='admin_backup'),
]
