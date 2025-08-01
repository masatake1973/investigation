# investigators/resources.py

from import_export import resources, widgets, fields
from .models import Investigator, FieldOfExpertise, Area

class InvestigatorResource(resources.ModelResource):
# 多対多フィールドをカスタマイズ
    fields_of_expertise = fields.Field(
        column_name='fields_of_expertise',
        attribute='fields_of_expertise',
        widget=widgets.ManyToManyWidget(FieldOfExpertise, field='name')
    )
    areas = fields.Field(
        column_name='areas',
        attribute='areas',
        widget=widgets.ManyToManyWidget(Area, field='name')
    )

    class Meta:
        model = Investigator
        # インポートするフィールドを明示的に指定
        fields = (
            'id', 'name', 'gender', 'age', 'address', 'phone_number', 'email',
            'total_assignments', 'notes', 'fields_of_expertise', 'areas'
        )
        # 上記以外のフィールドを除外
        exclude = ('photo', 'created_at', 'updated_at')