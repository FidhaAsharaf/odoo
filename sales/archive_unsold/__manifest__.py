{
    'name': "quick_task_2",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    "depends": ["base", "mail", "product", "purchase"],
    'data': [
        'data/location_data.xml',
        # 'views/product_product_views.xml',
        'data/ir_cron.xml',
    ],

    'application': True,
    'installable': True,
    'sequence': 2,
}
