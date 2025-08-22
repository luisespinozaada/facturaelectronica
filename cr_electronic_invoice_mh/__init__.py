# -*- coding: utf-8 -*-

from . import models

def post_init_hook(cr, registry):
    from odoo import api, SUPERUSER_ID
    with api.Environment.manage():
        env = api.Environment(cr, SUPERUSER_ID, {})
        # Run the Odoo migration command
        cr.execute("INSERT INTO ir_module_module (name, state) VALUES (%s, %s)", ('views_migration_17', 'to install'))
        env['ir.module.module'].update_list()
        module = env['ir.module.module'].search([('name', '=', 'views_migration_17')])
        module.button_immediate_install()