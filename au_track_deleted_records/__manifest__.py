{
    'name': 'Deleted Records Tracker',
    'version': '17.0.1.0.0',
    'summary': 'Track and audit deleted records with screenshots in Odoo 17',
    'description': """
Deleted Records Tracker for Odoo 17
===================================

This module logs **deleted records** across the system, showing details like:
- Model Name
- Record ID
- Deleted By
- Timestamp
- Screenshot of deletion

**Key Features**
----------------
✅ View deleted records in **Settings → Technical → Deleted Records**  
✅ Takes screenshots automatically when deletion happens  
✅ Skip logging system-heavy tables like `mail.message`, `mail.followers`, `ir.attachment`  
✅ Dedicated form & tree views  
✅ Delete old logs with **Actions → Delete Records Upto**  

**Required Package**
--------------------
```bash
sudo pip3 install pyscreenshot
""",
    'author': 'Mudassir Amin',
    'website': 'https://mudassir.odoo@gmail.com',
    'license': 'LGPL-3',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'views/actions.xml',

        # 1. Security must be loaded first
        'security/deleted_records_security.xml',
        'security/ir.model.access.csv',

        # 2. Views before menus, so menus can link to views properly
        'views/deleted_log_views.xml',

        # 3. Menus after views
        'views/deleted_records_menu.xml',

        # 4. Wizards after menus (depends on views)
        'wizards/delete_old_logs_views.xml',

        # 5. Actions last (use wizard + views)
        'views/actions.xml',

        # 6. Server actions or automation last
        # 'data/delete_log_server_action.xml',
    ],
    'images': ['static/description/logo.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
