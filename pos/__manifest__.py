{
    'name': "pos_task",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    "depends": ["base", "mail", "product", "point_of_sale"],
    'data': [
        'views/product_brand_views.xml',
        'views/product_rating_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_task/static/**/*',

        ],
    },
    'application': True,
    'installable': True,
    'sequence': 2,
}
