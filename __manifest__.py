{
    'name': 'Student Manager',
    'version': '1.0',
    'summary': 'Manage student information',
    'category': 'Education',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
    ],
    'installable': True,
    'application': True,
}