{
    'name': 'Centro Sanitario - Gestión de Documentos',
    'version': '1.0.0',
    'category': 'Healthcare',
    'summary': 'Módulo para gestión de documentos clínicos, permisos y auditoría',
    'author': 'Equilibrium Dev Team',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'mail',
        'cs_resident',
    ],
    'data': [
        'security/ir.model.access.csv',
        'security/record_rules.xml',
        'data/ir_sequence.xml',
        'views/cs_document_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
