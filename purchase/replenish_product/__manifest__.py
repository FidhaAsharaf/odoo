{
    'name': "replenish_product",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    "depends": ["base", "mail", "product", "purchase"],
    'data': [
        'data/ir_cron.xml',
        'views/product_product_views.xml',
        # 'views/new_view.xml',

    ],

    'application': True,
    'installable': True,
    'sequence': 2,
}
