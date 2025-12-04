"""
Модуль для форматирования Word-документов по ГОСТ 7.32-2017
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import re


class GOSTFormatter:
    """Форматирует Word-документы в соответствии с ГОСТ 7.32-2017"""

    def __init__(self, input_file, progress_callback=None):
        """
        Инициализация форматера

        Args:
            input_file: путь к исходному Word-файлу
            progress_callback: функция для обновления прогресса (опционально)
        """
        self.doc = Document(input_file)
        self.input_file = input_file
        self.progress_callback = progress_callback

    def _update_progress(self, message, percent):
        """Обновляет прогресс через callback"""
        if self.progress_callback:
            self.progress_callback(message, percent)

    def set_margins(self):
        """Устанавливает поля документа по ГОСТ"""
        sections = self.doc.sections
        for section in sections:
            section.left_margin = Inches(3/2.54)      # 3 см
            section.right_margin = Inches(1/2.54)     # 1 см
            section.top_margin = Inches(2/2.54)       # 2 см
            section.bottom_margin = Inches(2/2.54)    # 2 см

    def set_font_properties(self, run, font_name='Times New Roman', size=14, 
                          bold=False, italic=False):
        """Устанавливает свойства шрифта"""
        run.font.name = font_name
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = RGBColor(0, 0, 0)

        # Устанавливаем шрифт для сложных скриптов (для совместимости)
        r = run._element
        rPr = r.get_or_add_rPr()
        rFonts = rPr.find(qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.append(rFonts)
        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
        rFonts.set(qn('w:cs'), font_name)

    def replace_quotes(self, text):
        """
        Заменяет кавычки-лапки на кавычки-ёлочки
        Учитывает открывающие и закрывающие кавычки
        """
        if not text:
            return text

        # Заменяем все варианты прямых кавычек на временный маркер
        text = text.replace('"', '"').replace('"', '"').replace('"', '"')

        # Теперь заменяем парные кавычки на ёлочки
        result = []
        in_quotes = False
        i = 0

        while i < len(text):
            if text[i] == '"':
                if not in_quotes:
                    result.append('«')
                    in_quotes = True
                else:
                    result.append('»')
                    in_quotes = False
            else:
                result.append(text[i])
            i += 1

        return ''.join(result)

    def replace_dashes(self, text):
        """Заменяет длинные тире на средние"""
        if text:
            return text.replace('—', '–')
        return text

    def process_text_replacements(self, paragraph):
        """Обрабатывает замены текста в абзаце (тире и кавычки)"""
        for run in paragraph.runs:
            if run.text:
                run.text = self.replace_dashes(run.text)
                run.text = self.replace_quotes(run.text)

    def format_lists(self, paragraph):
        """Форматирует маркированные списки с тире –"""
        if paragraph._element.pPr is not None:
            numPr = paragraph._element.pPr.find(qn('w:numPr'))
            if numPr is not None:
                numId = numPr.find(qn('w:numId'))

                if numId is not None and numId.get(qn('w:val')) != '0':
                    text = paragraph.text
                    paragraph._element.pPr.remove(numPr)

                    for run in paragraph.runs:
                        run.text = ''

                    if paragraph.runs:
                        paragraph.runs[0].text = '– ' + text.lstrip()
                    else:
                        paragraph.add_run('– ' + text.lstrip())

                    for run in paragraph.runs:
                        self.set_font_properties(run, size=14)

    def format_paragraph(self, paragraph, style_type='normal', heading_level=None):
        """Форматирует абзац в соответствии с ГОСТ"""
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        paragraph_format = paragraph.paragraph_format
        paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        paragraph_format.line_spacing = 1.5
        paragraph_format.space_before = Pt(0)
        paragraph_format.space_after = Pt(0)

        if style_type == 'normal':
            paragraph_format.first_line_indent = Inches(1.25/2.54)
            for run in paragraph.runs:
                self.set_font_properties(run, size=14)

        elif style_type == 'heading' and heading_level:
            paragraph_format.first_line_indent = Inches(0)
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                self.set_font_properties(run, size=14, bold=True)

    def format_all_paragraphs(self):
        """Форматирует все абзацы в документе"""
        total_paragraphs = len(self.doc.paragraphs)

        for idx, paragraph in enumerate(self.doc.paragraphs):
            self.process_text_replacements(paragraph)
            self.format_lists(paragraph)

            if not paragraph.text.strip():
                paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                paragraph_format = paragraph.paragraph_format
                paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
                paragraph_format.space_before = Pt(0)
                paragraph_format.space_after = Pt(0)
                continue

            style_name = paragraph.style.name if paragraph.style else ''

            if 'Heading' in style_name or 'Заголовок' in style_name:
                self.format_paragraph(paragraph, style_type='heading', heading_level=1)
            else:
                self.format_paragraph(paragraph, style_type='normal')

            progress = int((idx / total_paragraphs) * 30) + 20
            self._update_progress(f"Форматирование абзаца {idx + 1} из {total_paragraphs}", progress)

    def format_tables(self):
        """Форматирует таблицы в документе"""
        for table in self.doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        self.process_text_replacements(paragraph)

                        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        paragraph_format = paragraph.paragraph_format
                        paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE

                        for run in paragraph.runs:
                            self.set_font_properties(run, size=14)

    def remove_auto_hyphenation(self):
        """Отключает автоматическую расстановку переносов"""
        for paragraph in self.doc.paragraphs:
            pPr = paragraph._element.get_or_add_pPr()
            no_hyphen = OxmlElement('w:suppressAutoHyphens')
            pPr.append(no_hyphen)

    def set_character_spacing_normal(self):
        """Устанавливает обычный межзнаковый интервал"""
        for paragraph in self.doc.paragraphs:
            for run in paragraph.runs:
                rPr = run._element.get_or_add_rPr()
                spacing = OxmlElement('w:spacing')
                spacing.set(qn('w:val'), '0')
                rPr.append(spacing)

    def add_page_numbers(self, position='footer', alignment='center', skip_first=True):
        """
        Добавляет номера страниц с правильным шрифтом Times New Roman

        Args:
            position: 'footer' или 'header'
            alignment: 'center', 'right', 'left'
            skip_first: не нумеровать первую страницу (по ГОСТ)
        """
        for idx, section in enumerate(self.doc.sections):
            if position == 'footer':
                footer = section.footer
            else:
                footer = section.header

            # Первая секция - без номера если skip_first=True
            if idx == 0 and skip_first:
                # Включаем разные колонтитулы для первой страницы
                section.different_first_page_header_footer = True
                continue

            # Очищаем существующие параграфы
            for para in footer.paragraphs:
                para.clear()

            # Создаём новый параграф для номера страницы
            if footer.paragraphs:
                paragraph = footer.paragraphs[0]
            else:
                paragraph = footer.add_paragraph()

            # Устанавливаем выравнивание
            if alignment == 'center':
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif alignment == 'right':
                paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif alignment == 'left':
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT

            # Добавляем run с номером страницы
            run = paragraph.add_run()

            # Устанавливаем шрифт Times New Roman для номера
            self.set_font_properties(run, 'Times New Roman', 14, False, False)

            # Вставляем поле номера страницы
            fldChar1 = OxmlElement('w:fldChar')
            fldChar1.set(qn('w:fldCharType'), 'begin')

            instrText = OxmlElement('w:instrText')
            instrText.set(qn('xml:space'), 'preserve')
            instrText.text = 'PAGE'

            fldChar2 = OxmlElement('w:fldChar')
            fldChar2.set(qn('w:fldCharType'), 'end')

            run._r.append(fldChar1)
            run._r.append(instrText)
            run._r.append(fldChar2)

            # Устанавливаем форматирование параграфа
            paragraph_format = paragraph.paragraph_format
            paragraph_format.space_before = Pt(0)
            paragraph_format.space_after = Pt(0)

    def format_document(self, add_page_numbers=True):
        """Выполняет полное форматирование документа по ГОСТ"""
        self._update_progress("Установка полей...", 10)
        self.set_margins()

        self._update_progress("Форматирование абзацев и замена символов...", 20)
        self.format_all_paragraphs()

        self._update_progress("Форматирование таблиц...", 60)
        self.format_tables()

        self._update_progress("Отключение переносов...", 70)
        self.remove_auto_hyphenation()

        self._update_progress("Настройка интервалов...", 80)
        self.set_character_spacing_normal()

        if add_page_numbers:
            self._update_progress("Добавление номеров страниц...", 90)
            # skip_first=True - первая страница без номера
            self.add_page_numbers(position='footer', alignment='center', skip_first=True)

        self._update_progress("Завершение...", 95)

    def save(self, output_file=None):
        """Сохраняет отформатированный документ"""
        if output_file is None:
            name, ext = os.path.splitext(self.input_file)
            output_file = f"{name}_formatted{ext}"

        self.doc.save(output_file)
        self._update_progress("Готово!", 100)
        return output_file
