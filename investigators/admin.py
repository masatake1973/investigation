from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Investigator, FieldOfExpertise, Area, InvestigationHistory
from .resources import InvestigatorResource

# Register your models here.
# admin.site.register(Investigator)
# admin.site.register(FieldOfExpertise)
# admin.site.register(Area)
# admin.site.register(InvestigationHistory)

# Investigatorモデルの管理サイトをカスタマイズ
@admin.register(Investigator)
class InvestigatorAdmin(ImportExportModelAdmin):
    resource_class = InvestigatorResource
    # 管理画面の一覧に表示するフィールド
    list_display = ('name', 'gender')
    
    # 検索機能を追加するフィールド
    search_fields = ('name', 'age')
    
    # 絞り込み機能を追加するフィールド
    list_filter = ('gender',)

# FieldOfExpertiseモデルの管理サイトをカスタマイズ
@admin.register(FieldOfExpertise)
class FieldOfExpertiseAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Areaモデルの管理サイトをカスタマイズ
@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    
# InvestigationHistoryモデルの管理サイトをカスタマイズ
@admin.register(InvestigationHistory)
class InvestigationHistoryAdmin(admin.ModelAdmin):
    list_display = ('investigator', 'assignment_date', 'assignment_details')
    list_filter = ('investigator',)
    search_fields = ('investigator', 'assignment_date')
