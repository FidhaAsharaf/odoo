{
    'name': "add_delivery",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    "depends": ["base", "mail", "product", "sale_management"],
    'data': [
        # 'views/res_partner_views.xml',
        # 'views/project_task_stage.xml',
        'data/delivery_data.xml',

    ],

    'application': True,
    'installable': True,
    'sequence': 2,
}
