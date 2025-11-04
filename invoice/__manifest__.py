{
    'name': "invoice",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    "depends": ["base", "mail", "product", "purchase"],
    'data': [
        'views/account_move_views.xml',
        # 'views/project_task_stage.xml',
        # 'views/new_view.xml',

    ],

    'application': True,
    'installable': True,
    'sequence': 2,
}
