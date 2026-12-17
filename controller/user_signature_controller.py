# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
from odoo.addons.mail.controllers.thread import ThreadController


class UserSignatureController(ThreadController):

    @http.route()
    def mail_message_post(self, thread_model, thread_id, post_data, context=None, **kwargs):
        allow_add_signature = request.env["ir.config_parameter"].sudo().get_bool('x_user_signatures.permission')
        post_data['email_add_signature'] = allow_add_signature
        user_signature = post_data.pop('user_signature', None)
        if user_signature and allow_add_signature:
            post_data['body'] = post_data.get('body', '') + f"<div>{user_signature}</div>"
        return super().mail_message_post(thread_model, thread_id, post_data, context=context, **kwargs)
