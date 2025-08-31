from odoo import http
from odoo.http import request

class StudentController(http.Controller):
    
    @http.route('/student/manager', type='http', auth='user', website=True)
    def student_manager(self, **kw):
        students = request.env['student.student'].search([])
        return request.render('student_manager.student_list', {
            'students': students
        })