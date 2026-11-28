# -*- coding: utf-8 -*-
{
    'name': "Mi Primer Módulo",
    'summary': "Práctica inicial de desarrollo en Odoo 18",
    'description': "Primer módulo personalizado en Odoo 18.",
    'author': "Javier Almeida",
    'website': "https://github.com/programadorjavier",
    'category': 'Productivity',
    'version': '18.0.1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}

