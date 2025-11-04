from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ProjectTask(models.Model):
    _inherit = 'project.task'

    def create(self, vals):
        task = super(ProjectTask, self).create(vals)
        user_list=[]
        user_ids = task.user_ids
        for user in user_ids:
            if user:
                task_limit = user.task_limit
                open_tasks = self.search_count([
                    ('user_ids', 'in', user.id),
                    ('stage_id.fold', '=', False)
                ])
                if open_tasks > task_limit:
                    user_list.append(user.name)
        if user_list:
            raise ValidationError(f"Cannot assign more open tasks to the following user: {', '.join(user_list)}")
        return task

    def write(self, vals):
        user_list=[]
        for task in self:
            for user in task.user_ids:
                if user:
                    task_limit = user.task_limit
                    open_tasks = self.search_count([
                        ('user_ids', 'in', user.id),
                        ('stage_id.fold', '=', False)
                    ])
                    if open_tasks > task_limit:
                        user_list.append(user.name)
        if user_list:
            raise ValidationError(f"Cannot assign more open tasks to the following user: {', '.join(user_list)}")
        return super(ProjectTask, self).write(vals)