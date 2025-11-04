{
    "name": "field_widget",
    "version": "18.0.1.1",
    "license": "LGPL-3",
    "author": "Cybrosys",
    "depends": ["base", "web", "product"],
    "data": [
        "views/range_slider_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "field_widget/static/src/xml/range_slider.xml",
            "field_widget/static/src/js/range_slider.js",
        ],
    },
    "application": True,
    "installable": True,
    "sequence": 2,
}

