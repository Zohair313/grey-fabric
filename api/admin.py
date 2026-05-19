# pyrefly: ignore [missing-import]
from django.contrib import admin
from django.http import HttpResponse
from .models import Stock, FabricColor, ContactSettings
from import_export.admin import ImportExportModelAdmin
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import io

@admin.register(ContactSettings)
class ContactSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        if self.model.objects.count() > 0:
            return False
        return super().has_add_permission(request)

class FabricColorInline(admin.TabularInline):
    model = FabricColor
    extra = 1

@admin.register(Stock)
class StockAdmin(ImportExportModelAdmin):
    list_display = ('ref_no', 'name', 'category', 'weight', 'stock_quantity', 'price_per_meter')
    list_filter = ('category', 'is_grey', 'is_dyed')
    search_fields = ('name', 'ref_no', 'composition')
    inlines = [FabricColorInline]
    actions = ['export_to_pdf']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('ref_no', 'name', 'category', 'weight', 'stock_quantity', 'image')
        }),
        ('Technical Specifications', {
            'fields': ('composition', 'construction', 'fabric_width', 'finish', 'special_process')
        }),
        ('Commercials', {
            'fields': ('price_per_meter', 'validity_days', 'is_grey', 'is_dyed')
        }),
        ('Media Reference', {
            'fields': ('photo_color_ref',)
        }),
    )

    @admin.action(description="Export selected to PDF")
    def export_to_pdf(self, request, queryset):
        buffer = io.BytesIO()
        # Using A4 landscape for more width
        from reportlab.lib.pagesizes import A4
        doc = SimpleDocTemplate(buffer, pagesize=landscape(A4), rightMargin=20, leftMargin=20, topMargin=20, bottomMargin=20)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        elements.append(Paragraph("<b>Grey Fabric - Comprehensive Inventory Report</b>", styles['Title']))
        elements.append(Spacer(1, 12))
        
        # Table Header
        header = [
            "Ref No", "Name", "Category", "Composition", "Construction", 
            "Width", "Finish", "Weight", "Stock", "Price", "Type", "Val."
        ]
        data = [header]
        
        for obj in queryset:
            fabric_type = "Grey" if obj.is_grey else "Dyed"
            if obj.is_grey and obj.is_dyed: fabric_type = "G/D"
            
            data.append([
                obj.ref_no or "-",
                obj.name[:20], # Truncate long names
                obj.category,
                obj.composition or "-",
                obj.construction or "-",
                obj.fabric_width or "-",
                obj.finish or "-",
                obj.weight,
                obj.stock_quantity,
                f"{obj.price_per_meter}",
                fabric_type,
                f"{obj.validity_days}d"
            ])
        
        # Create Table with dynamic column widths
        # A4 landscape width is ~842 points
        t = Table(data, repeatRows=1)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2A1F17')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 1), (-1, -1), 7),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('WORDWRAP', (0, 0), (-1, -1), True),
        ]))
        
        elements.append(t)
        doc.build(elements)
        
        pdf = buffer.getvalue()
        buffer.close()
        
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="comprehensive_inventory.pdf"'
        response.write(pdf)
        return response
