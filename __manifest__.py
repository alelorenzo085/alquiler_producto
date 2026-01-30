# alquiler_producto/__manifest__.py
{
    'name': 'Alquiler de productos',
    'version': '1.0',
    'author': 'Alejandro Lorenzo',
    'category': 'Custom',
    'summary': 'Gestión de Alquiler de Productos',
    'depends': ['base', 'garantias'],
    'data': [
        'security/ir.model.access.csv',
        'views/alquiler_producto_views.xml',
    ],
    'icon': '/alquiler_producto/static/description/icon55.png',
    'installable': True,
    'application': True,
}