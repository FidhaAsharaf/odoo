{
    'name': "clear_cart",
    'version': "18.0.1.1",
    'License': "LGPL-3",
    'author': "Cybrosys",
    'data': [
        'views/clear_cart_views.xml',
    ],
    'application': True,
    'auto_install': True,
    'installable': True,
    'sequence': 2,
    "depends": ["base", "mail", "website","website_sale"],
}
