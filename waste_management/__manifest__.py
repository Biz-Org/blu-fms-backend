{
    'name': 'Waste Management',
    'version': '18.0.2.1',
    'category': 'Operations/Waste Management',
    'summary': 'FMS Waste Management — entries, segregation, collection, recycling, disposal and compliance',
    'description': """
Waste Management
================
End-to-end waste lifecycle for FMS: dashboard, waste entries, segregation,
collection schedule, pickup tracking, vendors, recycling, disposal, compliance,
analytics, settings and audit.

Standard Odoo dependencies
--------------------------
* base / web / mail — core, UI assets, chatter & activities
* contacts — waste vendors linked to res.partner
* product — waste materials as product.product
* uom — quantity units (kg and related UoM)
* stock — storage / pickup locations (stock.location)
* hr — responsible employees / drivers (hr.employee)
* fleet — collection vehicles (fleet.vehicle)
    """,
    'author': 'Biz-Org',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'mail',
        'contacts',
        'product',
        'uom',
        'stock',
        'hr',
        'fleet',
    ],
    'data': [
        'security/waste_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'waste_management/static/src/app/app.scss',
            'waste_management/static/src/app/responsive.scss',
            'waste_management/static/src/app/app.xml',
            'waste_management/static/src/app/demo_data.js',
            'waste_management/static/src/app/app.js',
        ],
    },
    'installable': True,
    'application': True,
}
