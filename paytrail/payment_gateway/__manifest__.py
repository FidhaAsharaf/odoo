# {
#     'name': "payment_gateway",
#     'version': "18.0.1.1",
#     'license': "LGPL-3",
#     'author': "Cybrosys",
#     'depends': ['payment'],
#     'data': [
#             'data/payment_provider_data.xml',
#             'data/payment_method_data.xml',
#             # 'views/payment_provider_views.xml',
#     ],
#     'application': False,
#     'installable': True,
#     'sequence': 2,
# }
{
    "name": "Paytrail Payment",
    "version": "1.0",
    "author": "Your Company",
    "category": "Accounting/Payment Providers",
    "depends": ["payment"],
    "data": [
        "data/payment_provider_data.xml",
        # "data/payment_method_data.xml",
        "views/payment_paytrail_templates.xml",
        "views/payment_provider_views.xml",
    ],
    "license": "LGPL-3",
    "installable": True,
}