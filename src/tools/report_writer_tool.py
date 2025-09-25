"""
Report Writer Tool - Handles PDF and Excel report generation.
"""

from crewai_tools import BaseTool
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import xlsxwriter
import os
from typing import Dict, Any

class ReportWriterTool(BaseTool):
    """Tool for generating PDF and Excel reports."""
    
    name: str = "Report Writer Tool"
    description: str = "Generate PDF and Excel reports from financial data and analysis"
    
    def _run(self, report_type: str, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        Generate reports in specified format.
        
        Args:
            report_type: Type of report to generate (pdf, excel)
            data: Data dictionary containing report content
            **kwargs: Additional parameters for report customization
            
        Returns:
            dict: Report file path and metadata
        """
        try:
            if report_type == "pdf":
                return self._generate_pdf_report(data, **kwargs)
            elif report_type == "excel":
                return self._generate_excel_report(data, **kwargs)
            else:
                return {"error": f"Unknown report type: {report_type}"}
                
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    def _generate_pdf_report(self, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Generate a PDF report."""
        title = kwargs.get('title', 'Financial Report')
        filename = kwargs.get('filename', f"financial_report_{len(os.listdir('data/reports')) + 1}.pdf")
        report_path = f"data/reports/{filename}"
        
        # Create PDF document
        doc = SimpleDocTemplate(report_path, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Add title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=1  # Center alignment
        )
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        
        # Add content sections
        content = data.get('content', {})
        
        for section_title, section_data in content.items():
            # Section header
            story.append(Paragraph(section_title, styles['Heading2']))
            story.append(Spacer(1, 12))
            
            # Section content
            if isinstance(section_data, list) and len(section_data) > 0:
                # Create table for tabular data
                table_data = [list(section_data[0].keys())]  # Headers
                for row in section_data:
                    table_data.append(list(row.values()))
                
                table = Table(table_data)
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 14),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(table)
            else:
                # Add as paragraph
                story.append(Paragraph(str(section_data), styles['Normal']))
            
            story.append(Spacer(1, 12))
        
        # Build PDF
        doc.build(story)
        
        return {
            "report_path": report_path,
            "report_type": "pdf",
            "status": "success"
        }
    
    def _generate_excel_report(self, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Generate an Excel report."""
        title = kwargs.get('title', 'Financial Report')
        filename = kwargs.get('filename', f"financial_report_{len(os.listdir('data/reports')) + 1}.xlsx")
        report_path = f"data/reports/{filename}"
        
        # Create Excel workbook
        workbook = xlsxwriter.Workbook(report_path)
        worksheet = workbook.add_worksheet('Financial Report')
        
        # Add title
        title_format = workbook.add_format({
            'bold': True,
            'font_size': 16,
            'align': 'center'
        })
        worksheet.merge_range('A1:D1', title, title_format)
        
        # Add content
        row = 3
        content = data.get('content', {})
        
        for section_title, section_data in content.items():
            # Section header
            header_format = workbook.add_format({
                'bold': True,
                'font_size': 12,
                'bg_color': '#D3D3D3'
            })
            worksheet.write(row, 0, section_title, header_format)
            row += 1
            
            # Section data
            if isinstance(section_data, list) and len(section_data) > 0:
                # Add headers
                headers = list(section_data[0].keys())
                for col, header in enumerate(headers):
                    worksheet.write(row, col, header, header_format)
                row += 1
                
                # Add data rows
                for data_row in section_data:
                    for col, value in enumerate(data_row.values()):
                        worksheet.write(row, col, value)
                    row += 1
            else:
                worksheet.write(row, 0, str(section_data))
                row += 1
            
            row += 1  # Add spacing between sections
        
        workbook.close()
        
        return {
            "report_path": report_path,
            "report_type": "excel",
            "status": "success"
        }
