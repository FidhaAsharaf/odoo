{
    'name': "systray_icon",
    'version': "18.0.1.1",
    'license': "LGPL-3",
    'author': "Cybrosys",
    'depends': ["base", "web"],
    "data": [
            'views/res_company_views.xml',
        ],
    'assets': {

        'web.assets_backend': [
            "systray_icon/static/src/js/systray_icon.js",
            "systray_icon/static/src/xml/systray_icon.xml",
        ],
    },

    'application': True,
    'installable': True,
    'sequence': 2,
}
