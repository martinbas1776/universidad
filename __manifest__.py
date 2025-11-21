# -*- coding: utf-8 -*-
{
    'name': "universidad",

    'summary': "universidad",

    'description':
    """
    Una universidad es una institución académica de enseñanza superior e investigación que otorga títulos académicos en diferentes disciplinas. Se puede ubicar en uno o varios lugares llamados campus.
    """,

    'author': "martin",
    'website': "https://es.wikipedia.org/wiki/Universidad",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'reports/report_profesor.xml',
        'reports/report_asignatura.xml',
        'reports/report_facultad.xml',
        'views/views.xml',
        'views/templates.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,

    # only loaded in demonstration mode
    'demo': [],
}

